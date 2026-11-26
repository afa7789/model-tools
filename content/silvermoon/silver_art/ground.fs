#version 330
in vec2 fragTexCoord;
in vec4 fragColor;
uniform sampler2D texture0;
uniform sampler2D noise_a;
uniform sampler2D noise_b;
uniform sampler2D palette;
uniform float clock;
uniform sampler2D shade;
uniform vec2 shade_origin;
uniform vec2 shade_size;
uniform vec3 view;
uniform vec2 hearth;
uniform vec2 valley;
// Metres beyond the edge where the dark starts and where it is whole.
uniform vec2 murk_range;
out vec4 finalColor;
//TONES

#define T(n) tone_##n
float band(float lo, float hi, float v) { float t = clamp((v - lo) / (hi - lo), 0.0, 1.0); return t * t * (3.0 - 2.0 * t); }
float cell(int k, ivec2 i) {
    ivec2 at = i & 255;
    if (k < 3) return texelFetch(noise_a, at, 0)[k];
    return texelFetch(noise_b, at, 0)[k - 3];
}
float at(int k, vec2 p) {
    vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f);
    ivec2 i = ivec2(floor(p));
    return mix(mix(cell(k, i), cell(k, i + ivec2(1, 0)), f.x), mix(cell(k, i + ivec2(0, 1)), cell(k, i + ivec2(1, 1)), f.x), f.y);
}
float fbm2(int k, vec2 p) { return (at(k, p) * 0.5 + at(k, p * 2.0 + vec2(17.3, 31.7)) * 0.25) / 0.75; }
float fbm(int k, vec2 p) { return (at(k, p) * 0.5 + at(k, p * 2.0 + vec2(17.3, 31.7)) * 0.25 + at(k, p * 4.0 + vec2(34.6, 63.4)) * 0.125) / 0.875; }
vec2 voronoi(vec2 p) {
    ivec2 c = ivec2(floor(p)); float first = 9.0, second = 9.0, tint = 0.0;
    for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) {
        ivec2 i = c + ivec2(x, y);
        vec2 at_ = vec2(i) + 0.15 + 0.7 * vec2(cell(4, i), cell(4, i + ivec2(41, 97)));
        float d = distance(at_, p);
        if (d < first) { second = first; first = d; tint = cell(4, i + ivec2(7, 13)); } else second = min(second, d);
    }
    return vec2(second - first, tint);
}
vec4 mask(int layer, vec2 p) {
    float rows = (valley.y + 92.0) * 4.0;
    // Half a texel in, or one layer would bleed into the next.
    float row = clamp((p.y + 46.0) * 4.0, 0.5, rows - 0.5) + rows * float(layer);
    return texture(texture0, vec2((p.x + 46.0) / (valley.x + 92.0), row / (rows * 3.0)));
}

void main() {
    vec2 s = fragTexCoord * vec2(textureSize(texture0, 0));
    vec2 px = floor((vec2(gl_FragCoord.x, -gl_FragCoord.y) / view.z) + view.xy) + 0.5;
    float u = px.x / (40.0 * 0.70710678), v = px.y / (40.0 * 0.70710678 * 0.81915204);
    float x = (u + v) * 0.5, y = (v - u) * 0.5;
    vec2 p = vec2(x, y);
    vec2 w2 = p + (vec2(fbm(0, p * 0.55), fbm(1, p * 0.55)) - 0.5) * 1.7;
    vec4 a = mask(0, w2), b = mask(1, w2);
    vec2 firm = (p * 3.0 + w2) * 0.25;
    vec4 fb = mask(1, firm), fc = mask(2, firm);
    float forest = a.r, road = a.g, village = a.b, field = a.a;
    float rock = fb.r, cave = fb.g, ford = b.a, wet = fb.b;
    float grain = fbm2(3, p * 4.5);

    float n = fbm(2, p * 0.22);
    vec3 c = mix(T(grass_0_82), T(grass_0_98), band(0.25, 0.75, n));
    c = mix(c, T(grass_dry_0_82), band(0.58, 0.78, fbm(2, p * 0.4 + vec2(40, 0))));
    c = mix(c, T(dirt_0_85), band(0.70, 0.76, fbm(2, p * 0.8 + vec2(0, 70))) * 0.8);
    if (forest > 0.28) {
        vec3 l = mix(T(forest_1_0), T(mud_0_95), band(0.35, 0.8, fbm(2, p * 0.7 + vec2(9, 0))) * 0.75);
        l = mix(l, T(leather_0_85), band(0.86, 0.88, at(3, p * 9.0)) * 0.5);
        l = mix(l, T(grass_0_72), band(0.6, 0.7, n));
        c = mix(c, l, band(0.3, 0.75, forest));
    }
    c *= 0.9 + 0.2 * grain;
    c = mix(c, T(grass_dry_0_95), band(0.90, 0.92, at(3, p * 11.0 + vec2(5, 0))) * 0.5);

    if (village > 0.2) {
        float m = fbm(2, p * 0.45 + vec2(3, 8));
        vec3 soil = mix(T(dirt_0_88), T(dirt_1_06), band(0.3, 0.72, m));
        soil = mix(soil, T(mud_0_95), band(0.66, 0.72, fbm(2, p * 0.9)) * 0.8) * (0.92 + 0.16 * grain);
        soil = mix(soil, T(thatch_0_9), band(0.9, 0.92, at(3, p * vec2(3, 14))) * 0.6);
        c = mix(c, soil, band(0.42, 0.56, village + (grain - 0.5) * 0.35) * (1.0 - band(0.68, 0.76, m) * 0.5));
    }
    float edge = road + (grain - 0.5) * 0.3;
    if (edge > 0.22) {
        c = mix(c, T(mud_0_9), band(0.22, 0.36, edge) * 0.65);
        vec3 packed_ = mix(T(dirt_0_92), T(dirt_1_12), band(0.3, 0.7, fbm(2, p * 1.1))) * (0.93 + 0.14 * grain);
        packed_ = mix(packed_, T(stone_1_05), band(0.88, 0.9, at(3, p * 7.0)) * 0.75);
        c = mix(c, packed_, band(0.42, 0.56, edge));
    }
    if (field > 0.45) {
        float furrow = sin((y + (at(2, p * vec2(0.5, 0.1)) - 0.5) * 0.5) * 6.2831853 / 0.9);
        vec3 soil = mix(T(mud_0_85), T(dirt_1_0), band(-0.5, 0.6, furrow)) * (0.88 + 0.22 * grain);
        soil = mix(soil, T(grass_dry_0_85), band(0.5, 0.9, furrow) * band(0.72, 0.8, at(3, p * 7.0)));
        c = mix(c, soil, band(0.45, 0.55, field));
    }
    if (rock > 0.2 || cave > 0.28) {
        vec2 vo = voronoi(p * 0.9);
        vec3 r = mix(T(ash_0_8), T(stone_cool_0_75), vo.y) * (0.6 + 0.4 * band(0.02, 0.14, vo.x));
        c = mix(c, r, band(0.35, 0.55, rock + (grain - 0.5) * 0.2));
        vec3 f = mix(T(mud_0_8), T(stone_0_72), band(0.3, 0.75, fbm(2, p * 0.9))) * (0.86 + 0.24 * grain);
        f = mix(f, T(rust_ore_0_65), band(0.94, 0.95, at(3, p * 6.0)) * 0.6);
        c = mix(c, f, band(0.42, 0.56, cave + (grain - 0.5) * 0.2));
    }
    float away = distance(p, hearth);
    if (away < 6.0 && village > 0.25) {
        away += (fbm(2, p * 0.7) - 0.5) * 2.6;
        vec2 vo = voronoi(p * 1.9);
        vec3 st = mix(T(stone_0_72), T(stone_0_92), vo.y);
        st = mix(st, T(moss_stone_0_8), band(0.72, 0.8, vo.y));
        st = mix(T(mud_0_82), st * (0.93 + 0.14 * grain), band(0.03, 0.12, vo.x));
        st = mix(st, T(soot_1_1), (1.0 - band(1.0, 1.8, away)) * 0.6);
        c = mix(c, st, (1.0 - band(3.5, 4.4, away)) * band(0.3, 0.5, village));
    }
    float w = wet + (grain - 0.5) * 0.1;
    if (w > 0.12) {
        c = mix(c, T(mud_0_9), band(0.12, 0.22, w) * 0.85);
        c = mix(c, T(mud_0_7), band(0.3, 0.36, w));
        if (w > 0.46) {
            vec3 wa = mix(T(water_1_05), T(water_0_86), band(0.55, 0.8, w));
            wa = mix(wa, T(water_0_68), band(0.82, 0.95, w) * band(0.3, 0.7, fbm(2, p * vec2(0.5, 0.25))));
            // The river runs south, and its pale runs through a short ramp as it goes.
            float flow = fbm2(3, vec2(x * 2.6 + sin(y * 0.8 - clock * 0.5) * 0.8, y * 0.55 - clock * 0.5));
            // Nothing at all at zero: a still river is the one paint.py paints.
            flow += 0.025 * (sin(clock * 2.6 + y * 1.4) - sin(y * 1.4));
            wa = mix(wa, T(water_pale_0_8), band(0.66, 0.69, flow) * 0.75);
            wa = mix(wa, T(water_0_8), (1.0 - band(0.28, 0.32, flow)) * 0.6);
            if (ford > 0.3) {
                vec2 vo = voronoi(p * 2.3);
                vec3 bed = mix(T(dirt_0_95), T(stone_1_05), vo.y);
                bed = mix(T(mud_0_8), bed, band(0.04, 0.2, vo.x));
                bed = mix(bed, T(water_1_2), 0.42 + 0.3 * grain);
                bed = mix(bed, T(water_pale_1_1), band(0.72, 0.75, flow) * 0.5);
                wa = mix(wa, bed, band(0.3, 0.6, ford));
            }
            wa = mix(wa, T(water_pale_0_95), band(0.48, 0.5, w) * (1.0 - band(0.53, 0.56, w)) * 0.6);
            c = mix(c, wa, band(0.46, 0.49, w));
        }
    }
    float outside = max(max(-x, x - valley.x), max(-y, y - valley.y));
    c *= mix(vec3(1.0), vec3(0.5, 0.56, 0.62), band(-1.5, 7.0, outside));
    c *= mix(vec3(1.0), vec3(0.55, 0.57, 0.64), fc.r * 0.7);
    c *= mix(vec3(1.0), vec3(0.64, 0.68, 0.80), texture(shade, (px - shade_origin) / shade_size).r);
    ivec3 i = ivec3(round(clamp(c, 0.0, 1.0) * 63.0));
    int k = i.r * 4096 + i.g * 64 + i.b;
    // The clear colour of renderer.zig: the picture ends in it, not at an edge.
    vec3 murk = vec3(0.0549, 0.0667, 0.0588);
    finalColor = vec4(mix(texelFetch(palette, ivec2(k % 512, k / 512), 0).rgb, murk, band(murk_range.x, murk_range.y, outside)), 1.0);
}
