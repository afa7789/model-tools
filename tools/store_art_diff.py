#!/usr/bin/env python3
"""Portão perceptual da arte da loja (tasks/arte-loja.md, "Check"): nenhum espaço repete outro.

    python3 tools/store_art_diff.py <dir> [--limite 0.25]

Compara cada par de imagens do diretório (png/jpg, sem descer em subpastas) por dHash 16x16 (256 bits) da
imagem inteira e de janelas recortadas: para cada proporção da lista (1:1, 16:9, 3:1, 2:3) a maior janela que
cabe, em 5 escalas e 5x5 posições. A distância de um par é a menor entre janelas da mesma proporção (mais a das
imagens inteiras), em fração dos bits com relevo: célula chapada nas duas (céu, papel) não conta, senão duas
artes com muito céu liso pareceriam iguais (com dHash puro, 119 pares de pranchas distintas da Library caíam).
Recorte da mesma arte em outro tamanho acha alguma janela quase igual na outra; arte diferente não. Falha (sai
1) se algum par fica abaixo do limite.
A logo é a mesma em todo espaço de propósito: `<dir>/logos.tsv` (arquivo<TAB>x<TAB>y<TAB>largura<TAB>altura,
escrito por tools/store_art/capsules.sh) diz onde ela está, e a caixa vira chapada antes do hash.
Só precisa do ImageMagick (magick): sem PIL, sem numpy.
"""
import argparse
import itertools
import pathlib
import subprocess
import sys

WORK = 384  # lado maior da imagem de trabalho (a janela menor ainda tem dezenas de px por célula do hash)
ASPECTS = {"1:1": 1.0, "16:9": 16 / 9, "3:1": 3.0, "2:3": 2 / 3}
SCALES = (1.0, 0.9, 0.8, 0.7, 0.6)
SPOTS = (0.0, 0.25, 0.5, 0.75, 1.0)  # posição da janela na folga, de uma ponta à outra (x e y)
COLS, ROWS = 17, 16  # 16 diferenças por linha x 16 linhas = 256 bits
FLAT = 3.0  # diferença de cinza (0-255) abaixo disto é chapado: o bit não diz nada
MIN_BITS = 64  # par de janelas com menos bits com relevo que isto é céu/papel nos dois: não compara
EXTS = {".png", ".jpg", ".jpeg"}


def logo_boxes(folder):
    """{arquivo: [(x, y, w, h)]} de <dir>/logos.tsv (ausente = nenhuma logo marcada)."""
    boxes = {}
    tsv = folder / "logos.tsv"
    for line in tsv.read_text().splitlines() if tsv.exists() else []:
        name, *nums = line.split("\t")
        boxes.setdefault(name, []).append(tuple(int(n) for n in nums))
    return boxes


def load_gray(path, boxes):
    """Imagem em cinza com as caixas da logo chapadas, reduzida a WORK no lado maior: (largura, altura, bytes)."""
    w, h = map(int, subprocess.check_output(["magick", "identify", "-format", "%w %h", f"{path}[0]"]).split())
    k = WORK / max(w, h)
    tw, th = max(1, round(w * k)), max(1, round(h * k))
    mask = []
    for x, y, bw, bh in boxes:
        mask += ["-draw", f"rectangle {x},{y} {x + bw - 1},{y + bh - 1}"]
    raw = subprocess.check_output(["magick", f"{path}[0]", "-background", "white", "-alpha", "remove",
                                   "-colorspace", "Gray", "-fill", "gray50", *mask,
                                   "-resize", f"{tw}x{th}!", "-depth", "8", "gray:-"])
    return tw, th, raw


def integral(w, h, px):
    """Imagem integral (h+1 x w+1) para média de caixa em O(1)."""
    acc = [[0] * (w + 1)]
    for y in range(h):
        row, run = [0], 0
        for x in range(w):
            run += px[y * w + x]
            row.append(acc[y][x + 1] + run)
        acc.append(row)
    return acc


def box_mean(acc, x0, y0, x1, y1):
    x1, y1 = max(x1, x0 + 1), max(y1, y0 + 1)
    s = acc[y1][x1] - acc[y0][x1] - acc[y1][x0] + acc[y0][x0]
    return s / ((x1 - x0) * (y1 - y0))


def dhash(acc, x, y, w, h):
    """dHash da janela (x, y, w, h): (bits, relevo). Bit = célula maior que a vizinha da direita; relevo =
    a diferença passa de FLAT (área chapada dá bit 0 nas duas imagens e não pode contar como igual)."""
    xs = [x + round(w * c / COLS) for c in range(COLS + 1)]
    ys = [y + round(h * r / ROWS) for r in range(ROWS + 1)]
    bits = relief = 0
    for r in range(ROWS):
        cells = [box_mean(acc, xs[c], ys[r], xs[c + 1], ys[r + 1]) for c in range(COLS)]
        for c in range(COLS - 1):
            bits = (bits << 1) | (cells[c] > cells[c + 1])
            relief = (relief << 1) | (abs(cells[c] - cells[c + 1]) > FLAT)
    return bits, relief


def windows(w, h):
    """(classe, x, y, ww, wh): a imagem inteira e as janelas de cada proporção, escala e posição."""
    out = [("inteira", 0, 0, w, h)]
    for name, ratio in ASPECTS.items():
        bw, bh = (w, w / ratio) if w / h < ratio else (h * ratio, h)
        for s in SCALES:
            ww, wh = round(bw * s), round(bh * s)
            spots = {(round((w - ww) * fx), round((h - wh) * fy)) for fx in SPOTS for fy in SPOTS}
            out += [(name, x, y, ww, wh) for x, y in sorted(spots)]
    return out


def hashes(path, boxes):
    w, h, px = load_gray(path, boxes)
    acc = integral(w, h, px)
    table = {}
    for cls, x, y, ww, wh in windows(w, h):
        table.setdefault(cls, []).append(dhash(acc, x, y, ww, wh))
    return table


def window_distance(a, b):
    """Fração dos bits com relevo (em uma das duas) que diferem; relevo só de um lado conta como diferente.
    Chapado nas duas fica de fora. Pouco relevo nas duas = 1.0 (não há o que comparar)."""
    (bits_a, rel_a), (bits_b, rel_b) = a, b
    seen = rel_a | rel_b
    if seen.bit_count() < MIN_BITS:
        return 1.0
    differ = ((bits_a ^ bits_b) & rel_a & rel_b) | (rel_a ^ rel_b)
    return differ.bit_count() / seen.bit_count()


def distance(a, b):
    """Menor distância entre janelas da mesma classe."""
    best = 1.0
    for cls, ha in a.items():
        for x, y in itertools.product(ha, b.get(cls, [])):
            best = min(best, window_distance(x, y))
    return best


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("dir")
    ap.add_argument("--limite", type=float, default=0.25)
    args = ap.parse_args()
    files = sorted(p for p in pathlib.Path(args.dir).iterdir() if p.suffix.lower() in EXTS)
    if len(files) < 2:
        print(f"ERRO: menos de 2 imagens em {args.dir}")
        return 2
    logos = logo_boxes(pathlib.Path(args.dir))
    table = {p.name: hashes(p, logos.get(p.name, [])) for p in files}
    pairs = sorted((distance(table[a.name], table[b.name]), a.name, b.name)
                   for a, b in itertools.combinations(files, 2))
    bad = [p for p in pairs if p[0] < args.limite]
    for d, a, b in pairs[:8] + bad[8:]:
        print(f"{'FALHA' if d < args.limite else 'ok   '} {d:6.1%}  {a}  x  {b}")
    verdict = "FALHOU" if bad else "PASSOU"
    print(f"{verdict}: {len(files)} imagens, {len(pairs)} pares, {len(bad)} abaixo de {args.limite:.0%}, "
          f"menor distância {pairs[0][0]:.1%}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
