"""Strikes: the arms of a melee motion keyed on the weapon, over the reference's body.

A retargeted KayKit strike copies where the reference's arm bones point. That is not enough to
read as a strike on our figures: KayKit swings a blade held square to the forearm with its wrist
and its whole body, and our weapons are skinned to the forearm itself, each model its own way (a
spear carried upright, a sword held forward, bare claws), in either hand. So the striking arm is
keyed here from what a strike must show: where the hand is and where the weapon points at the
wind-up, at the contact and after it. The legs, the torso and the head stay the reference's.

  grip    {"L": blade, "R": blade}: the weapon in each hand as the vector wrist -> tip in the
          forearm's rest frame (anim_refresh.grips measures it on the mesh); None: a bare hand,
          which strikes along the forearm. Without a grip the right hand strikes bare. STILL
          for a side: that arm waits in the stance whenever it is not the one striking (a fist
          the mesh fuses to the leg tears as soon as the reference swings it).
  STRIKES per KayKit motion: "hands" (one / two / dual) and "keys" [(samples from contact,
          hand, weapon)], hand = where the wrist is from the shoulder in arm lengths, weapon =
          where the blade points, both as (out, forward, up), out = away from the body on the
          arm's own side. Before and after the keys the arm is in the idle stance.

A weapon in the left hand mirrors the whole motion. The forearm takes the one turn that points
the blade as keyed and puts the wrist nearest its place (reach); the root's step and the legs are
scaled down together to ROOT_MAX body heights, the torso's pitch to TORSO_MAX degrees.
"""
import math

import rig_families as RF
import rig_poses as P

ROOT_MAX = 0.10         # body heights the root may travel in a strike (the weapon does the work)
TORSO_MAX = 28.0        # degrees of torso pitch range
LEAD, TAIL = 4, 9       # samples from the stance to the contact, and back to the stance
NARROW = 0.5            # share kept of the free arm's sideways reach (rig_retarget.NARROW)
WIDE = math.radians(110)    # a weapon's turn between two keys from which it goes over the top
OVER = (0.0, -0.9, 1.2)     # up and forward (armature axes): what such a turn passes through
OFF_GRIP = 0.45         # forearm lengths down the shaft where a two-handed grip's other hand goes
STILL = (0.0, 0.0, 0.0)     # a grip's blade for an arm that must not move

_HIGH = ((0.25, -0.05, 0.75), (0.10, -0.60, 0.80))          # hand over the shoulder, blade up and back
_DOWN = ((0.05, 0.82, -0.22), (0.0, 0.78, -0.62))            # arm out ahead and low, blade forward and down
_CHOP = [(-3, *_HIGH), (-2, (0.25, -0.10, 0.80), (0.10, -0.70, 0.70)), (0, *_DOWN), (2, *_DOWN)]
# two-handed dual overhead slam (dual_chop, "own"): both arms raise compactly above and AHEAD of the shoulders
# (never laid back behind the shoulders, which on forward-bent brute/mech arms flung saws and claws straight behind
# or stretched them overhead) and slam down ahead of the body
_DUAL_UP = ((0.36, 0.22, 0.68), (0.14, 0.42, 0.90))
_DUAL_DOWN = ((0.22, 0.86, -0.16), (0.06, 0.84, -0.54))
_DUAL_CHOP = [(-3, *_DUAL_UP), (-2, (0.38, 0.18, 0.72), (0.14, 0.36, 0.92)), (0, *_DUAL_DOWN), (2, *_DUAL_DOWN)]
_SIDE = ((0.80, -0.15, -0.12), (0.80, -0.60, -0.05))        # arm out to the side below the shoulder, blade out and back
_ACROSS = ((-0.30, 0.70, 0.0), (-0.75, 0.65, -0.05))        # arm across the chest, blade past the target
_SLICE = [(-3, *_SIDE), (-2, (0.80, -0.25, -0.12), (0.70, -0.70, -0.05)),
          (-1, (0.50, 0.65, 0.02), (0.55, 0.85, 0.0)), (0, *_ACROSS), (2, *_ACROSS)]
# a diagonal cut runs sideways as much as down: from high and wide on the weapon's side to low across the body
# (a chop stays in the plane ahead, a flat slice at one height)
_LOW = ((-0.45, 0.55, -0.30), (-0.65, 0.35, -0.70))          # arm across and low, blade down past the target
_DIAGONAL = [(-3, (0.70, -0.10, 0.50), (0.80, -0.35, 0.50)), (-2, (0.70, -0.20, 0.55), (0.75, -0.45, 0.50)),
             (-1, (0.30, 0.70, 0.15), (0.35, 0.90, 0.10)), (0, *_LOW), (2, *_LOW)]
# a heavy diagonal club/blade sweep (slice_diagonal): wound up high and wide AHEAD of the shoulder (never laid back
# behind the torso) and brought diagonally across OUT AHEAD at mid height so a big club reaches the target instead of
# burying its crown in the striker's own knees/shins
_DIAG_OUT = ((-0.18, 0.88, -0.08), (-0.54, 0.64, -0.55))
_DIAGONAL_CUT = [(-3, (0.64, 0.18, 0.56), (0.58, 0.12, 0.80)), (-2, (0.68, 0.14, 0.60), (0.62, 0.08, 0.78)),
                 (-1, (0.30, 0.78, 0.18), (0.28, 0.94, 0.12)), (0, *_DIAG_OUT), (2, *_DIAG_OUT)]
_BACK = ((0.15, -0.40, -0.25), (0.0, 1.0, 0.05))            # hand drawn back at the hip, blade at the target
_OUT = ((0.0, 0.97, 0.0), (0.0, 1.0, -0.05))                # arm straight at the target, blade along it
_STAB = [(-3, *_BACK), (-2, (0.15, -0.45, -0.25), (0.0, 1.0, 0.08)), (0, *_OUT), (2, *_OUT)]
# a weapon carried upright cannot be pushed out ahead (the forearm lies along it): it stabs overhand,
# tipped from over the shoulder down onto the target
_JAB = ((0.10, 0.35, -0.22), (0.0, 1.0, 0.0))                # couched: level at chest height, tip at the target
_OVERHAND = [(-3, (0.20, -0.45, -0.15), (0.0, 0.85, 0.50)), (-2, (0.20, -0.60, -0.20), (0.0, 0.97, 0.20)),
             (0, *_JAB), (2, *_JAB)]
# a rider's lance is couched: drawn back level beside the hip, the tip already at the target, and thrust level and
# forward past the mount's head on the weapon's side, the tip at the body height of a target on foot. (Raised overhead
# and stabbed steeply down at a foot target, it read as a club blow that ended in the ground beside the mount's snout,
# short of the target and under the line to it.)
_LANCED = ((0.30, 0.92, -0.20), (0.04, 0.95, -0.30))
_COUCHED = ((0.38, -0.22, -0.30), (0.03, 0.97, -0.22))
_LANCE = [(-3, *_COUCHED), (-2, (0.40, -0.30, -0.30), (0.03, 0.97, -0.22)), (0, *_LANCED), (2, *_LANCED)]
# a rider's chop (the standing _CHOP lays the blade back over the shoulder, a body length behind the rider and into a
# banner on his back, and brings it down straight ahead: through the mount's neck and head). Raised above and AHEAD of
# the shoulder, blade up and tipped at the target, never back; brought down ahead on the weapon's side, the tip turned
# in past the mount's nose: the blade passes beside the neck and ends at the target
_RIDER_UP = ((0.30, 0.15, 0.70), (0.20, 0.25, 0.95))
_RIDER_DOWN = ((0.40, 0.72, -0.25), (-0.12, 0.88, -0.45))
_RIDER_CHOP = [(-3, *_RIDER_UP), (-2, (0.30, 0.10, 0.74), (0.20, 0.18, 0.96)), (0, *_RIDER_DOWN), (2, *_RIDER_DOWN)]
# on a mount much wider than a horse (a kodo: rig_motions ROLES "kodo") the same blow lands further out and ahead, the
# tip turned OUT: turned in past a horse's nose, a mace ended on the kodo's own head, half a mount short of the target
_WIDE_DOWN = ((0.55, 0.80, -0.22), (0.14, 0.92, -0.38))
_WIDE_CHOP = [(-3, *_RIDER_UP), (-2, (0.30, 0.10, 0.74), (0.20, 0.18, 0.96)), (0, *_WIDE_DOWN), (2, *_WIDE_DOWN)]
# a rider's second cut must not repeat the chop: wound up OUT at the weapon's side, blade out and up (never behind the
# rider: it went low and back along the mount's flank, and ended parked upright ahead, a cut that never came down on
# the target), it comes round ahead and down on the weapon's side, outside the mount's neck, and ends beside its head,
# the tip barely turned in (turned in past a horse's nose, a long spear ended through a rhino's wide head)
_RIDER_CUT = ((0.38, 0.78, -0.18), (-0.08, 0.93, -0.35))
_RIDER_SWEEP = [(-3, (0.72, 0.12, 0.45), (0.80, 0.12, 0.60)), (-2, (0.74, 0.08, 0.48), (0.82, 0.05, 0.60)),
                (-1, (0.62, 0.55, 0.12), (0.45, 0.85, 0.10)), (0, *_RIDER_CUT), (2, *_RIDER_CUT)]
# a gun: levelled at the target; seen from above a muzzle that only climbs does not read, so the shot throws the
# weapon straight back along the ground (rig_motions._held shoves the body with it), then it settles level again
_LEVEL = ((0.10, 0.58, -0.12), (0.0, 1.0, 0.0))
_SHOT = [(-2, *_LEVEL), (-1, *_LEVEL), (0, (0.10, 0.28, -0.06), (0.0, 0.95, 0.30)), (1, (0.10, 0.32, -0.08), (0.0, 0.97, 0.24)),
         (4, *_LEVEL), (12, *_LEVEL)]
# a two-handed rifle shot (shoot_2h): solved on the unit's own arm ("own") so rifles carried levelled ahead stay at
# chest/shoulder height instead of dropping to the hip (n00D/n01L) or snapping 45 deg overhead on recoil (hrif). The
# kick drives the rifle straight back into the shoulder with a controlled ~8 deg muzzle climb (plus _held's torso rock)
# and settles smoothly over two samples rather than popping in one frame
_AIM_2H = ((0.08, 0.44, -0.06), (0.0, 1.0, 0.02))
_SHOT_2H = [(-2, *_AIM_2H), (-1, *_AIM_2H), (0, (0.08, 0.24, -0.02), (0.0, 0.99, 0.14)),
            (1, (0.08, 0.29, -0.04), (0.0, 0.99, 0.10)), (2, (0.08, 0.38, -0.05), (0.0, 1.0, 0.05)),
            (4, *_AIM_2H), (10, *_AIM_2H)]
# a bow, read from the game's camera (56 degrees above the ground): the bow arm points at the target and the stave
# stands upright across it (leaning out it points at the camera from one side, leaning far ahead it lies down like a staff); the string hand pulls back along the ground
# and on the release snaps open while the bow holds its aim (a small kick: KICK_MAX). Everything is over four samples after the shot.
FOLLOW = 4                                                  # samples after the shot that both arms stay as loosed
_CANT = (0.0, 0.15, 1.0)                                    # the stave: upright, its top limb a little ahead
# loosed: the top limb rocks at the target by KICK_MAX degrees at most. It rocked 28 (to 37 off upright): three samples
# of a stave lying half down in the middle of a held aim, which from the match camera read as the bow flicking down to
# its carry and back up. The shot shows in the string hand flying open and the trunk coming forward, not in the stave.
KICK_MAX = 6.0
_KICKED = (0.0, 0.24, 0.97)
# the bow hand is ACROSS, toward the string side: side-on, the arrow passes in front of the chest and beside the cheek,
# not through the head (straight ahead of the bow shoulder, the line from the string hand to it crossed the face)
ACROSS = -0.30
_BOWED = ((ACROSS, 0.92, 0.02), _CANT)



def _bow(raise_, aim, kick):
    """A bow arm's keys: up on the target two samples in, held there through the draw (the string hand's _DRAW), the
    kick of the release, and up on the target through FOLLOW samples before it comes down (the follow-through: the
    game squeezes what comes after the contact into what is left of the cooldown, about 0.4 s for an archer, so the
    hold is half of that and the way down the other half, with no sample spent standing in the carry)."""
    return [(-6, *raise_), (-5, *aim), (-1, *aim), (0, *kick), (1, *kick), (2, *aim), (FOLLOW, *aim)]


_BOW = _bow(((0.10, 0.60, -0.20), (0.30, 0.30, 0.90)), _BOWED, ((ACROSS, 0.92, 0.08), _KICKED))
# a bow skinned along its forearm stands only on a forearm that hangs: the upper arm alone points at the target, the
# forearm drops under it and the stave rises above the hand
_BOWED_LOW = ((0.0, 0.52, -0.42), (0.0, 0.10, 1.0))
_LOW_KICK = ((0.0, 0.56, -0.40), (0.0, 0.19, 0.98))
_BOW_LOW = _bow(((0.0, 0.25, -0.60), (0.0, 0.0, 1.0)), _BOWED_LOW, _LOW_KICK)
# a bow the hand does not carry (skinned to the upper arm, the chest): it stays upright only while the upper arm
# hangs, so the forearm alone levels at the target and pushes out on the release
_BOW_AIM = ((0.02, 0.50, -0.55), (0.0, 1.0, 0.0))
_BOW_HUNG = _bow(((0.05, 0.35, -0.65), (0.0, 0.90, -0.35)), _BOW_AIM, ((0.02, 0.62, -0.48), (0.0, 1.0, 0.12)))
# the same bow shot high (bow_up): the upper arm swings a little forward and the stave cants with it, foot ahead
# and head back, as a bow aimed up does (swung far it reads as a lance); the release kicks the stave on forward
_BOW_UP = ((0.02, 0.60, -0.42), (0.0, 1.0, 0.12))
_BOW_LOB = _bow(((0.05, 0.40, -0.62), (0.0, 0.90, -0.35)), _BOW_UP, ((0.02, 0.74, -0.30), (0.0, 0.95, 0.30)))
# the string hand. The archer stands SIDE-ON through the draw (rig_motions._swayed turns the torso, bow shoulder at the
# target): square to the target the two hands were a shoulder's width apart across the shot and half an arm along it,
# so from the match camera the draw read as "holding the bow up" and the arrow could not lie on the line between the
# hands. Side-on, the string shoulder is behind the head and a hand just ahead of and above it IS at the cheek, the
# elbow behind on the line of the arrow (_nocked places the wrist as keyed and the elbow behind it on that line). The
# hand goes out to the bow as it comes up, draws back over three samples and holds. On the release it slides on back
# along the line and opens out (the beat that shows the shot), stays there for the follow-through and goes home with
# the bow: it never nocks and draws again after the shot (the game shows the draw BEFORE it, rig_motions.WINDUP).
# The arrow in the hand is laid on the line between the two hands by the unit's build (hand_unit: its own prop bone).
# the drawn hand is OUT on its own side of the shoulder: that is beside the cheek of a head that looks at the target
_DRAWN = ((0.26, 0.16, 0.20), (-0.15, 0.98, -0.02))
_LOOSED = ((0.38, -0.16, 0.20), (0.35, 0.80, 0.30))
# (a key on every sample of the pull: eased between two keys three samples apart, nearly all of it showed in one; the
# pull ends on the sample before the shot, where rig_motions.WINDUP holds it)
_DRAW = [(-5, (-0.30, 0.74, 0.04), (-0.30, 0.95, 0.0)), (-4, (-0.20, 0.62, 0.08), (-0.26, 0.96, 0.0)),
         (-3, (-0.04, 0.50, 0.12), (-0.22, 0.97, 0.0)), (-2, (0.11, 0.38, 0.16), (-0.18, 0.98, 0.0)), (-1, *_DRAWN),
         (0, *_LOOSED), (FOLLOW, *_LOOSED)]
DRAWN = (-5, -1, -1, 0)     # samples from the contact: the string forearm comes onto the line of the arrow, lies on it, leaves it
ELBOW_UP = 0.3      # how much the string elbow is lifted off the line of the arrow (0: it may hang under it)
_PALM = ((-0.10, 0.98, 0.0), (-0.10, 1.0, 0.0))
_PUSH = [(-3, (0.20, -0.30, -0.10), (0.10, 0.90, 0.35)), (-2, (0.20, -0.35, -0.10), (0.10, 0.90, 0.35)),
         (0, *_PALM), (4, *_PALM)]
_FIST = ((-0.05, 0.98, 0.05), (-0.05, 1.0, 0.0))
_PUNCH = [(-3, (0.20, -0.30, -0.10), (0.10, 0.90, 0.35)), (-2, (0.20, -0.35, -0.10), (0.10, 0.90, 0.35)),
          (0, *_FIST), (2, *_FIST)]
# an overarm throw (a spear, a bomb, a ladle of stew), read from the match camera: the hand cocks ABOVE the shoulder,
# never behind it, with the weapon upright and tipped at the target (laid back over the head, as a real overarm
# wind-up goes, a long weapon sat behind the thrower for two samples and from above the throw started at the back);
# then the arm whips out ahead, which is the travel along the ground that the camera reads. The whip has its own
# sample (-1: the hand ahead of the brow, the weapon tipped at the target), the last one with the weapon in the hand:
# from the cocked pose straight to the release, the weapon went up and vanished and never travelled at the target.
# The release is the arm at full stretch, level ahead (keyed on the unit's own arm, "own": on the family's re-keyed as
# turns the hand of an arm modelled bent ended at the chest), and the empty hand follows through down ahead.
_THROW = [(-3, (0.28, 0.06, 0.74), (0.08, 0.16, 0.98)), (-2, (0.28, 0.0, 0.80), (0.08, 0.05, 1.0)),
          (-1, (0.16, 0.50, 0.64), (0.04, 0.74, 0.67)),
          (0, (0.0, 0.97, 0.22), (0.0, 1.0, -0.05)), (2, (0.0, 0.94, 0.02), (0.0, 0.92, -0.40)),
          (4, (-0.05, 0.86, -0.20), (-0.05, 0.80, -0.60))]
# a javelin (a long spear thrown overarm): the overarm _THROW cocks the weapon UPRIGHT beside the head (an axe's
# wind-up), and from the match camera a long spear stood like a post and then was gone (e006). Here the arm is drawn
# BACK at shoulder height with the point already at the target, a little up, the shaft running back past the
# shoulder; held, it whips forward over the shoulder and lets go at full stretch (the release and follow-through
# are _THROW's)
_JAVELIN = [(-3, (0.30, -0.40, 0.40), (0.02, 0.88, 0.47)), (-2, (0.30, -0.48, 0.38), (0.02, 0.90, 0.43)),
            (-1, (0.22, 0.30, 0.60), (0.0, 0.93, 0.36)), *_THROW[3:]]
# a dart or a light javelin: cocked OUT beside the cheek (never behind the head, where it skewered a wide skull mask),
# point at the target, pushed straight out ahead (-1: dart still in hand advancing toward the target) and released at
# full stretch at shoulder height
_DARTED = ((0.06, 0.98, 0.12), (0.0, 1.0, -0.04))
_DART = [(-3, (0.46, 0.18, 0.18), (0.0, 0.99, 0.12)), (-2, (0.48, 0.12, 0.20), (0.0, 0.99, 0.10)),
         (-1, (0.24, 0.68, 0.16), (0.0, 1.0, 0.02)), (0, *_DARTED), (2, (0.06, 0.95, 0.08), (0.0, 1.0, -0.06)),
         (4, (0.04, 0.90, 0.02), (0.0, 1.0, -0.10))]
# a flat blade flung sidearm (a crescent, a glaive, a disc): the arm opens level out to its own side, never behind the
# shoulder (the overarm _THROW lays the weapon back over the head: a long blade sat behind the thrower, and from the
# match camera only travel along the ground reads), whips round ahead and lets go at the target; the empty hand
# follows through across the chest
_FLUNG = ((-0.16, 0.88, 0.04), (-0.32, 0.94, -0.05))
_SIDEARM = [(-3, (0.85, 0.10, 0.05), (0.97, 0.12, 0.05)), (-2, (0.88, 0.04, 0.08), (0.99, 0.02, 0.08)),
            (-1, (0.48, 0.72, 0.10), (0.45, 0.88, 0.05)),
            (0, (0.16, 0.98, 0.12), (0.12, 0.99, 0.02)), (2, *_FLUNG)]
# a worker's blow, read from the match camera (above, three-quarter): the wind-up is ONE short beat with the hand
# over the brow and the tool upright, tipped at the site (a strike's _HIGH lays the tool back over the shoulder: held
# through the ease into the contact it sat behind the worker for most of the loop); the contact, out ahead, is the
# held pose, so the tool travels along the ground toward the site
_RAISED = ((0.15, 0.30, 0.72), (0.0, 0.35, 0.94))
_TOOL = [(-1, *_RAISED), (0, (0.05, 0.75, -0.35), (0.0, 0.75, -0.65)), (1, (0.05, 0.75, -0.35), (0.0, 0.75, -0.65))]
# backhand: the arm cocks across the chest and rips outward, flat (a fan) or rising (a reverse grip)
_FLAT = ((0.60, 0.55, 0.05), (0.80, 0.55, 0.0))
_BACKHAND = [(-3, (-0.35, 0.40, 0.0), (-0.85, 0.35, 0.0)), (-2, (-0.40, 0.35, 0.0), (-0.90, 0.20, 0.0)),
             (-1, (0.15, 0.75, 0.02), (0.0, 1.0, 0.0)), (0, *_FLAT), (2, *_FLAT)]
_UP = ((0.55, 0.50, 0.55), (0.60, 0.45, 0.65))
_RISING = [(-3, (-0.40, 0.30, -0.40), (-0.60, 0.20, -0.75)), (-2, (-0.45, 0.25, -0.45), (-0.60, 0.05, -0.80)),
           (-1, (0.10, 0.75, 0.05), (0.0, 0.95, -0.25)), (0, *_UP), (2, *_UP)]
# a staff's head dips back and jabs at the target, level and low: from the hip, never over the shoulder
_AIMED = ((0.10, 0.62, -0.40), (0.0, 1.0, 0.10))
_POINT = [(-3, (0.20, -0.30, -0.40), (0.0, 0.80, 0.60)), (-2, (0.20, -0.40, -0.40), (0.0, 0.85, 0.50)),
          (0, *_AIMED), (2, *_AIMED)]
# a tall staff (its head two metres past the hand) is not couched at the hip: there its head lay at knee height, far
# under where the shot starts, and read as a pole. Nor is it laid level on the shoulder with its head on the target:
# from the match camera that read as a bazooka (half the shaft behind the head). Nor tipped 45 degrees forward from a
# hand at the chest: a staff gripped near its middle then ran its lower half down through the front leg and the hem,
# the butt by the feet, and from the high camera the head, as high as it was ahead, landed by the feet (a jab at the
# ground). The caster's aim: wound up, the staff is drawn UP upright (hand at the shoulder's height), OUT at its own
# side (hand half an arm out: on the centre line the shaft stood in front of the chest and the head over the face),
# and held; the shot drives the head out at the target nearly level (22 degrees up as keyed: the trunk's 12 degree
# lean and the arm take most of it), at the height of the target's body, and the staff SLIDES forward through the
# hand (hand_unit._slid, "slide": the shaft runs along its own line while it is tipped past its carry, so only a short
# butt stays behind the fist: nothing of it crosses the legs or sticks out behind); it kicks back, settles on the aim
# and goes home, sliding back as it rises. The head turns a little in toward the target's line, which swings the
# short butt out past the hip. The empty hand opens ("open")
_STAFF_DRAWN = ((0.50, 0.30, -0.06), (0.0, 0.18, 0.98))
_STAFF_THRUST = ((0.26, 0.86, -0.10), (-0.18, 0.90, 0.36))
_STAFF_RECOIL = ((0.30, 0.64, -0.14), (-0.15, 0.84, 0.52))
_STAFF_AIMED = ((0.28, 0.74, -0.12), (-0.15, 0.86, 0.48))
_SIGHT = [(-3, *_STAFF_DRAWN), (-2, *_STAFF_DRAWN), (0, *_STAFF_THRUST), (1, *_STAFF_THRUST), (3, *_STAFF_RECOIL),
          (5, *_STAFF_AIMED), (9, *_STAFF_AIMED)]
# the empty hand: ahead of the chest during the aim, thrown open ahead at the target on the shot (0.30 out, it read
# from the match camera as an arm flung level out to the side)
_OFFERED = ((0.12, 0.90, -0.04), (0.12, 0.98, 0.10))
_OFFER = [(-2, (0.22, 0.45, -0.30), (0.25, 0.85, -0.45)), (0, *_OFFERED), (8, *_OFFERED)]
# a chained weight: one full circle overhead, released forward
_SLING = [(-4, (0.15, 0.10, 0.80), (0.60, 0.0, 0.80)), (-3, (0.15, 0.0, 0.80), (0.0, -0.60, 0.80)),
          (-2, (0.10, 0.10, 0.80), (-0.60, 0.0, 0.80)), (-1, (0.10, 0.30, 0.80), (0.0, 0.60, 0.80)),
          (0, (0.0, 0.90, 0.20), (0.0, 0.95, -0.30)), (2, (0.0, 0.90, 0.20), (0.0, 0.95, -0.30))]
# a gun or a nozzle at the hip (hipfire_sweep, "own"+"faced"): stays braced at hip height on the unit's own arm
# (never shoved up to shoulder height like a bayonet jab), levelled horizontally, and pans smoothly side-to-side
# across the front in a readable spray sweep
_HIP_R, _HIP_L = (0.18, 0.34, -0.44), (0.08, 0.30, -0.44)
_HIP_C = (0.14, 0.36, -0.44)
_SWEEP = [(0, _HIP_R, (0.38, 0.92, 0.04)), (3, _HIP_R, (0.44, 0.90, 0.04)),
          (6, _HIP_C, (0.0, 1.0, 0.04)), (9, _HIP_L, (-0.42, 0.91, 0.04)),
          (11, _HIP_L, (-0.36, 0.93, 0.04)), (13, _HIP_C, (0.18, 0.98, 0.02))]
# a shield (or the free hand) punched out with the forearm across the body
# the forearm stays upright: a shield hangs along it, and turns into a roof when the forearm levels
_SHOVE = ((-0.05, 0.72, -0.66), (-0.10, 0.30, -0.95))       # hand low: at -0.30 a tall shield rose across the head
_BASH = [(-3, (0.20, -0.10, -0.50), (0.0, 0.0, -1.0)), (-2, (0.20, -0.20, -0.50), (0.0, -0.10, -1.0)),
         (0, *_SHOVE), (2, *_SHOVE)]
# a spin: wound up out-ahead (never straight behind), sweeps level across through the 360-degree root turn, and
# finishes across IN FRONT of the body (holding _SIDE at +7/+9 parked the blade horizontally straight behind for two
# frames after the body finished spinning back to face the target)
_SPIN_OUT = ((0.76, 0.22, 0.04), (0.88, 0.28, 0.0))
_SPIN_END = ((-0.26, 0.74, 0.04), (-0.62, 0.78, -0.04))
_SPIN = [(-3, *_SPIN_OUT), (-2, (0.78, 0.16, 0.04), (0.90, 0.20, 0.0)),
         (-1, (0.50, 0.70, 0.04), (0.48, 0.88, 0.0)), (0, *_ACROSS), (3, *_ACROSS),
         (5, (0.45, 0.72, 0.04), (0.42, 0.90, 0.0)), (7, *_SPIN_END), (9, *_SPIN_END)]


# a cast, read from the match camera (high, three-quarter): the open hand rises UP and OUT to its own side and holds
# (raised ahead of the face it came toward the camera as much as it rose, so on screen it hardly moved: "looks like the
# idle"; and a hand raised over the head crossed it, a cleaver through the horns); a long channel holds both hands out
# ahead at chest height and pumps them
_RAISE = ((0.68, 0.10, 0.68), (0.58, 0.14, 0.80))
_RAISED = [(-2, (0.45, 0.22, 0.05), (0.45, 0.45, 0.77)), (0, *_RAISE), (7, *_RAISE)]
_OUT_A, _OUT_B = ((0.15, 0.80, 0.10), (0.05, 0.95, 0.30)), ((0.20, 0.66, 0.22), (0.05, 0.85, 0.52))
_CHANNEL = [(0, *_OUT_A), (3, *_OUT_B), (6, *_OUT_A), (9, *_OUT_B), (12, *_OUT_A), (14, *_OUT_A)]
# with both hands full the main one lifts its weapon up and out to its side as it is carried (None: the stance's own
# line), the hand over the shoulder: pushed ahead at chest height (0.18 out, 0.52 ahead, under the shoulder) the glaive
# only moved toward the camera, which from above reads as the idle
_PRESENT = ((0.18, 0.52, -0.12), None)
_HOISTED = [(0, (0.48, 0.30, 0.42), None), (7, (0.48, 0.30, 0.42), None)]
_PRESENTED_LONG = [(0, *_PRESENT), (14, *_PRESENT)]
# a caster with a staff (cast_staff): the staff is lifted off the ground and held out ahead, upright, its head tipped
# at the target, while the hand that holds nothing is thrown open, out to its side and up; both held, then home
_LIFT = ((0.30, 0.60, 0.40), (0.05, 0.10, 1.0))
_LIFTED = [(0, *_LIFT), (4, *_LIFT)]
_OPEN = ((0.75, 0.25, 0.45), (0.70, 0.20, 0.70))
_OPENED = [(0, *_OPEN), (4, *_OPEN)]


# an axe swung from the side, down across the front: a builder's second tool must not repeat the hammer
_FELL = [(-2, (0.70, -0.10, 0.45), (0.75, -0.45, 0.50)), (0, (-0.20, 0.70, -0.30), (-0.50, 0.70, -0.50)),
         (1, (-0.20, 0.70, -0.30), (-0.50, 0.70, -0.50))]
# a pick raised over the brow, both hands, upright, and swung forward-down ahead of the body (drawn back behind the head
# the arms read as reaching backward; swung straight down at -0.85 it drove the pick between the worker's own feet)
_PICK = [(-1, (0.12, 0.32, 0.80), (0.0, 0.38, 0.92)), (0, (0.04, 0.86, -0.14), (0.0, 0.88, -0.48)),
         (1, (0.04, 0.86, -0.14), (0.0, 0.88, -0.48))]


# a tool swung from the side forward at the site: wind-up stays forward-out (swung 60 deg sideways it read from the
# match camera as striking away from the facing) and stops ahead
_AHEAD = ((-0.04, 0.90, -0.08), (-0.18, 0.95, -0.24))
_OUT_SIDE = ((0.44, 0.52, 0.22), (0.48, 0.78, 0.40))
_FLAT_CUT = [(-1, *_OUT_SIDE), (0, *_AHEAD), (1, *_AHEAD)]


# between the blows of a work loop the tool waits ahead of the body, angled forward-up (~43 deg: held straight up at
# 60 deg it foreshortened into a dot on top of the head from the match camera); every work clip starts and ends there
# (the game plays a builder's work clips back to back with no blend: a clip that starts and ends in the carry puts the
# tool back over the shoulder, on the worker's back, every few blows)
_READY = ((0.18, 0.52, -0.06), (0.08, 0.72, 0.69))


def _work(contacts, keys=_TOOL, hands="one"):
    """A builder's loop of blows: one strike per contact sample of the reference. The blows chain (after a contact
    the tool comes back to the ready pose ahead of the body, _READY, never to the carry), the clip starts and ends
    ready too, and the hand that holds nothing waits in the stance: the reference's free arm
    hangs back behind the shoulder for the whole loop."""
    return {"hands": hands, "keys": keys, "contacts": contacts, "lead": 3, "tail": 3, "chain": True, "free": "stance",
            "home": _READY}


def _one(keys, **more):
    return {"hands": "one", "keys": keys, **more}


# "hands": one (the armed hand), two (and the other hand on the shaft), dual (both strike), off (the
# hand that does not hold the weapon: a shield), free (that hand too, or the bare striking hand of a unit that holds nothing), none (the arms only hang in: a kick). "free": "stance":
# the other arm waits in the stance (the reference's guard arm, pulled back as the fist goes out, reads
# as a second motion at this size and drags a cape or a pauldron skinned to it). "upright":
# the keys for a weapon carried upright (UPRIGHT). "contacts": fixed contact samples, the clip is
# not cut to start at the wind-up (a work loop, a spray). "root": body heights the root may travel
# where ROOT_MAX is too little. "slide": the held staff slides along its own line while it is tipped forward past its
# carry (hand_unit._slid: a staff gripped at its middle and levelled keeps only a short butt behind the fist).
STRIKES = {
    "chop": _one(_CHOP, rider=_RIDER_CHOP, wide=_WIDE_CHOP), "jump_chop": _one(_CHOP), "fist_slam": _one(_CHOP), "big_arm_slam": _one(_CHOP),
    # lead 5: a cut with a key between the wind-up and the contact (-1: the blade passing the front) has four keys before
    # the contact; with LEAD they were each pushed a sample late (track) and the contact the game times its hit on
    # (rig_motions.WINDUP) was that passing key, a frame before the blade arrives
    "slice_diagonal": _one(_DIAGONAL_CUT, rider=_RIDER_SWEEP, own=True, lead=5), "claw_rake": _one(_DIAGONAL, lead=5),
    "slice_horizontal": _one(_SLICE, lead=5), "big_arm_swipe": _one(_SLICE, lead=5),
    "stab": _one(_STAB, upright=_OVERHAND, rider=_LANCE), "punch": _one(_PUNCH, free="stance"),
    "throw": _one(_THROW, free="stance", own=True, faced=True, lead=5), "dart": _one(_DART, free="stance", own=True, faced=True, lead=5),
    "throw_side": _one(_SIDEARM, free="stance", own=True, faced=True, lead=5), "javelin": _one(_JAVELIN, free="stance", own=True, faced=True, lead=5),
    # a grenade (or a flask) lobbed overarm by the hand that holds nothing while the other keeps its weapon in its hold
    # (z003's spell: the flamethrower stays at the hip, the front hand leaves the barrel and throws); the thrown thing
    # is the unit's own prop bone (its script keys it)
    "lob": {"hands": "cast", "keys": _THROW, "own": True, "lead": 5},
    "shoot_1h": _one(_SHOT, contacts=(3,), lead=3, tail=14, root=0.15), "burst_1h": _one(_SHOT, contacts=(3,), lead=3, tail=14, root=0.15),
    "shoot_2h": {"hands": "two", "keys": _SHOT_2H, "contacts": (3,), "lead": 3, "tail": 14, "root": 0.15, "own": True, "faced": True},
    "burst_2h": {"hands": "two", "keys": _SHOT, "contacts": (3,), "lead": 3, "tail": 14, "root": 0.15},
    # a crossbow the role holds levelled in both hands (idle_fwd): neither arm is keyed, both wait as the role holds
    # them. A weapon gripped ACROSS its forearm (a crossbow's stock in the rear hand) is rolled about its own line by
    # the elbow reach() picks: keyed as a rifle, the prod stood on end. The shot is the body's: rig_motions._BRACED
    "shoot_braced": {"hands": "none", "keys": [], "free": "stance", "contacts": (3,), "lead": 3, "tail": 14, "root": 0.22,
                     "cock": (5, 8, 9, 12)},      # samples after the shot: the front hand goes back to the string, pulls, returns
    # the bow comes down over the four samples after the follow-through (FOLLOW);
    # "cut": the clip ends when the arms are home (the reference stands on for a second: the game holds the last frame
    # anyway, and a clip longer than the cooldown has what comes after the contact played faster)
    "bow": {"hands": "pair", "keys": _BOW, "upright": _BOW_LOW, "bare": _BOW_HUNG, "off": _DRAW, "contacts": (7,), "lead": 7,
            "tail": 8, "cut": True},
    "bow_up": {"hands": "pair", "keys": _BOW, "upright": _BOW_LOW, "bare": _BOW_LOB, "off": _DRAW, "contacts": (7,), "lead": 7,
               "tail": 8, "cut": True},
    "reverse_slash": _one(_RISING, lead=5), "fan_gust": _one(_BACKHAND, lead=5), "staff_point": _one(_POINT),
    "staff_aim": _one(_SIGHT, tail=13, open=_OFFER, own=True, slide=True),
    "flail_sling": _one(_SLING, lead=6),
    "chop_2h": {"hands": "two", "keys": _CHOP},
    "slice_2h": {"hands": "two", "keys": _SLICE, "lead": 5},
    "stab_2h": {"hands": "two", "keys": _STAB, "upright": _OVERHAND, "rider": _LANCE},
    "spin_2h": {"hands": "two", "keys": _SPIN, "tail": 13, "lead": 5},
    "hipfire_sweep": {"hands": "two", "keys": _SWEEP, "contacts": (1,), "lead": 1, "tail": 16, "own": True, "faced": True},
    "dual_chop": {"hands": "dual", "keys": _DUAL_CHOP, "own": True, "faced": True},
    "dual_slice": {"hands": "dual", "keys": _DIAGONAL, "lead": 5},
    "dual_stab": {"hands": "dual", "keys": _STAB},
    "shield_bash": {"hands": "off", "keys": _BASH, "root": 0.22},      # the body goes in behind the shield
    "kick": {"hands": "none", "keys": []},
    # the staff stays planted at the side and the free hand is thrust at the target, held (a staff brought down
    # from overhead ends where staff_point's jab does: two look-alikes); with nothing held the striking hand pushes
    "cast_shoot": {"hands": "free", "keys": _PUSH},
    # a spell cast with something in the hand: the armed arm waits in the stance (a staff swung with the reference's
    # raised arms flips butt-first, lies through the trunk or goes behind the back) and the hands that hold nothing
    # cast; with both hands full the main one hoists its weapon (_HOISTED). Solved on the unit's own arms ("own"): an
    # arm modelled bent to carry something landed a forearm short of the key, the raised hand at the chin
    "cast_raise": {"hands": "cast", "keys": _RAISED, "armed": _HOISTED, "contacts": (7,), "lead": 5, "tail": 6, "own": True,
                   "faced": True},
    "cast_long": {"hands": "cast", "keys": _CHANNEL, "armed": _PRESENTED_LONG, "contacts": (5,), "lead": 4, "tail": 4},
    # both arms act (a cast leaves the armed one in the stance: with a staff in it the cast was one small hand); short
    # ("cut": 0.9 s): the game plays no attack clip while a spell clip runs, and a unit that casts every few seconds
    # (a Siren's Purge) stood through its shots in a two-second channel. Solved on the unit's own arms ("own"): on the
    # family's, the staff of an arm modelled bent swung out long on the way up and stood upright in one frame
    "cast_staff": {"hands": "dual", "keys": _OPENED, "armed": _LIFTED, "contacts": (3,), "lead": 3, "tail": 7, "cut": True,
                   "own": True},
    "tool_chop": _work((4, 11, 18), _FLAT_CUT),
    "tool_hammer": _work((3, 10, 17)),
    "tool_pickaxe": _work((4, 11, 18), _PICK, "two"),
}
UPRIGHT = -0.5      # cosine of the angle blade / forearm under which a weapon is carried upright


# ---------------------------------------------------------------- which hand
def _still(blade):
    return blade is not None and tuple(blade) == STILL


def _moving(grip):
    """The grip without its STILL arms: they hold nothing and never strike alone."""
    return {s: None if _still(b) else b for s, b in (grip or {}).items()}


def hands(spec, grip):
    """(striking sides, main side) for a grip {side: blade or None}: both for a dual strike,
    else the armed hand (the longer weapon of two), the right when bare unless the grip names the
    left alone (an empty blade: a bare hand that strikes); "off" strikes with the other hand,
    "none" with neither."""
    waits = {s for s, b in (grip or {}).items() if _still(b)}
    grip = _moving(grip)
    length = {s: math.sqrt(sum(c * c for c in grip.get(s) or ())) for s in "LR"}
    left = grip.get("L") is not None and grip.get("R") is None
    main = "L" if length["L"] > length["R"] or (left and not length["R"]) else "R"
    other = "L" if main == "R" else "R"
    off = other if length[main] or spec["hands"] != "free" else main        # nothing held: the hand that strikes casts
    if spec["hands"] == "cast":
        return tuple(s for s in (main, other) if not length[s] and s not in waits) or (main,), main
    return {"dual": ("L", "R"), "pair": (main, other), "off": (other,), "free": (off,), "none": ()}.get(spec["hands"], (main,)), main


def left_handed(spec, grip):
    """True when the strike is the left arm's: the reference's motion, made for the right, is mirrored."""
    sides, main = hands(spec, grip)
    return (sides[0] if spec["hands"] == "free" else main) == "L"


def keys_for(spec, blade, riding=False, second=False):
    """The strike's keys for the blade that strikes: the upright set when it is carried upright, a
    rider's own where the strike has them, the other hand's of a "pair" (a bow's string hand)."""
    if second:
        return spec["off"]
    if blade and "armed" in spec:
        return spec["armed"]
    if riding and "rider" in spec:
        return spec["rider"]
    if not blade:
        return spec.get("bare", spec["keys"])
    return spec["upright"] if "upright" in spec and P.unit(blade)[1] < UPRIGHT else spec["keys"]


def _swap(bone):
    return bone[:-1] + {"L": "R", "R": "L"}[bone[-1]] if bone.endswith((".L", ".R")) else bone


def mirror(pose, bones):
    """The pose's `bones` mirrored left to right: sides swapped, the turns about the bone's own
    axis and its side axis reversed (the families' rest frames are mirror images)."""
    out = dict(pose)
    for bone in bones:
        rx, ry, rz, lift, up = P.pad(pose.get(_swap(bone), ()))
        out[bone] = (rx, -ry, -rz, lift, up)
    return out


# ---------------------------------------------------------------- the body under the strike
def _pitch_range(family, poses, bone):
    """Range in degrees of a bone's pitch (side view) over the poses, with no jump at +-180."""
    angles = []
    for pose in poses:
        head, tail = P.joints(family, pose)[bone]
        a = math.degrees(math.atan2(head[1] - tail[1], tail[2] - head[2]))
        angles.append(a - 360.0 * round((a - angles[-1]) / 360.0) if angles else a)
    return max(angles) - min(angles)


def _toward(value, base, k):
    """A posed bone's turns and lift scaled by k about the clip's first pose `base`."""
    return tuple(b + (v - b) * k for v, b in zip(value[:4], base[:4])) + (value[4],)


def calm(family, poses, legs, torso, root_max=ROOT_MAX):
    """The reference steps and leans into its strikes; ours stand: the root's travel and the legs'
    turns (`legs`: those bones and the root, none when another layer carries the body) are scaled
    together, so the feet stay where they are, to ROOT_MAX body heights; the pitch of the torso
    and of the bone under it to TORSO_MAX degrees of the torso's range. Both are scaled about the
    clip's first pose: a naga's torso stands on a bone that is not upright at rest."""
    lifts = [P.pad(p.get("root", ()))[3] for p in poses]
    travel = max(lifts) - min(lifts)        # the whole range: a strike's clip starts mid-step
    k = min(1.0, root_max * RF.top(family) / travel) if travel > 1e-9 and legs else 1.0
    lean = min(1.0, TORSO_MAX / max(_pitch_range(family, poses, torso), 1e-9)) if torso else 1.0
    parents = RF.parents(family)
    trunk = ([torso] + ([parents[torso]] if torso in parents else [])) if torso else []
    first = {bone: P.pad(poses[0].get(bone, ())) for bone in [*legs, *trunk]}
    out = []
    for pose in poses:
        pose = dict(pose)
        for bone in legs:
            pose[bone] = _toward(P.pad(pose.get(bone, ())), (0.0, 0.0, 0.0, 0.0), k)
        for bone in trunk:
            value = P.pad(pose.get(bone, ()))
            pose[bone] = (first[bone][0] + (value[0] - first[bone][0]) * lean, *value[1:])
        out.append(pose)
    return out


# ---------------------------------------------------------------- the arm
def _world(side, v):
    """(out, forward, up) of a side's arm -> armature axes (x toward .L, y back, z up)."""
    return [v[0] if side == "L" else -v[0], -v[1], v[2]]


def _cone(w, cos_g, sin_g, steps=36):
    """The directions at the grip angle from the unit vector w."""
    u = P.unit(P.cross(w, (0.0, 0.0, 1.0) if abs(w[2]) < 0.9 else (1.0, 0.0, 0.0)))
    v = P.cross(w, u)
    turns = [2 * math.pi * k / steps for k in range(steps)]
    return [[cos_g * w[i] + sin_g * (math.cos(a) * u[i] + math.sin(a) * v[i]) for i in range(3)] for a in turns]


FACE = 1.0          # weight of a faced weapon's roll against the wrist's place (reach `face`)


def reach(shoulder, upper, fore, blade, hand, w, prev=None, along=None, face=None):
    """(upper arm direction, forearm direction) that point the blade along w with the wrist as
    near `hand` as the grip allows: the forearm lies on the cone the grip angle draws around w;
    of those directions the one that leaves the elbow an upper arm's length from the shoulder,
    low, and near the frame before (`prev`: its forearm direction). `along`: where the forearm
    lies in the frame the blade is given in, when that is not the frame's own axis (_own). `face` (where the weapon
    points, where the forearm points, both at the stance): a weapon with a face (a crook, a sickle, a crescent on a
    staff) keeps its roll, so of the cone the direction nearest the stance's forearm carried along by the shortest turn
    of the weapon wins: a staff lying nearly along the forearm has a narrow cone, on which a hand's breadth of
    elbow is half a turn of the staff about itself (the crook spun between the aim and the shot)."""
    kept = P.turn(face[0], w, face[1]) if face else None
    cos_g = max(-1.0, min(1.0, sum(p * q for p, q in zip(P.unit(blade), P.unit(along or (0.0, 1.0, 0.0))))))
    best = None
    for f in _cone(w, cos_g, math.sqrt(1.0 - cos_g * cos_g)):
        elbow = [hand[i] - fore * f[i] - shoulder[i] for i in range(3)]
        far = math.sqrt(sum(c * c for c in elbow)) or 1e-9
        cost = abs(far - upper) + 0.10 * upper * elbow[2] / far
        if prev is not None:
            cost += 0.15 * upper * math.dist(f, prev)
        if kept:
            cost += FACE * upper * math.dist(f, kept)
        if best is None or cost < best[0]:
            best = (cost, [c / far for c in elbow], f)
    return best[1], best[2]


def _limb(family, pose, limb):
    """(shoulder, upper arm length, forearm length, wrist, forearm frame) of a posed (upper, fore)."""
    js = P.joints(family, pose)
    arm, fore = js[limb[0]], js[limb[1]]
    return arm[0], math.dist(*arm), math.dist(*fore), fore[1], P.frames(family, pose)[limb[1]]


def _own(own, total):
    """A unit's own arm (hand_unit "own.<side>": its upper arm and its forearm as vectors in the family's bones' rest
    frames) as (upper arm line, forearm line, upper arm length, forearm length), the lengths in the unit's proportion
    and summing to `total`, the family's arm: a key's hand is in arm lengths, so only the proportion matters."""
    upper, fore = own[:3], own[3:]
    a, b = (math.sqrt(sum(c * c for c in v)) for v in (upper, fore))
    return P.unit(upper), P.unit(fore), total * a / (a + b), total * b / (a + b)


def _own_wrist(family, pose, limb, own):
    """Where the unit's own wrist is when the family's arm is posed so: the family's bones turn, the unit's lie in them."""
    shoulder, upper, fore, _, _ = _limb(family, pose, limb)
    line_u, line_f, len_u, len_f = _own(own, upper + fore)
    frames = P.frames(family, pose)
    turned = [[sum(frames[bone][i][k] * line[k] for k in range(3)) for i in range(3)] for bone, line in zip(limb, (line_u, line_f))]
    return [shoulder[i] + len_u * turned[0][i] + len_f * turned[1][i] for i in range(3)]


def stance(family, pose, limb, blade, axis=None, own=None):
    """A posed arm as a key: (hand from the shoulder in arm lengths, where the blade points),
    both in armature axes. `own`: the hand is the unit's own wrist (_own_wrist)."""
    shoulder, upper, fore, wrist, frame = _limb(family, pose, limb)
    if own:
        wrist = _own_wrist(family, pose, limb, own)
    b = P.unit(blade or axis or (0.0, 1.0, 0.0))
    return ([(wrist[i] - shoulder[i]) / (upper + fore) for i in range(3)],
            [sum(frame[i][k] * b[k] for k in range(3)) for i in range(3)])


def _forearm(family, pose, limb, own=None):
    """Where the forearm of a posed arm points, in armature axes (`own`: the unit's own, as it lies in the family's)."""
    frame = P.frames(family, pose)[limb[1]]
    line = _own(own, 1.0)[1] if own else (0.0, 1.0, 0.0)
    return [sum(frame[i][k] * line[k] for k in range(3)) for i in range(3)]


def _softened(rest, hand, weapon, soft):
    """A key `soft` of the way from the stance: a smaller arc for a mesh that tears on the full one."""
    return ([r + (h - r) * soft for r, h in zip(rest[0], hand)], P.unit(P.turn(rest[1], weapon, rest[1], soft)))


def track(spec, keys, contacts, count, rest, side, soft=1.0):
    """[(sample, hand, weapon, is contact)] of a side's arm: the stance, then per contact the
    strike's keys, the stance again (a "chain" of blows: no stance before the blows after the first; "home": that
    pose in place of the stance).
    Keys that fall on a taken sample are pushed one later."""
    lead, tail = spec.get("lead", LEAD), spec.get("tail", TAIL)
    if "home" in spec:      # the pose the clip starts from and returns to, where it is not the stance
        hand, weapon = spec["home"]
        rest = _softened(rest, _world(side, hand), P.unit(_world(side, weapon)), soft)
    out = [(0, *rest, False)]
    chain = spec.get("chain", False)
    for c in contacts:
        strike = [(c + at, *_softened(rest, _world(side, hand), P.unit(_world(side, weapon)) if weapon else rest[1], soft),
                   at == 0) for at, hand, weapon in keys]
        before = [] if chain and c != contacts[0] else [(c - lead, *rest, False)]
        after = [(c + tail, *rest, False)]
        for at, *key in [*before, *strike, *after]:
            out.append((min(max(at, out[-1][0] + 1), count - 1), *key))
    out.append((max(count - 1, out[-1][0] + 1), *rest, False))
    return out


def _swing(a, b, t):
    """The direction a weapon points at, `t` of the way from a to b. A turn wider than WIDE goes
    over the top and the front (through OVER), never the short way through the body or the ground."""
    if sum(p * q for p, q in zip(a, b)) > math.cos(WIDE):
        return P.unit(P.turn(a, b, a, t))
    over = P.unit([p + q + o for p, q, o in zip(a, b, OVER)])
    return _swing(a, over, 2 * t) if t < 0.5 else _swing(over, b, 2 * t - 1)


def at(keys, sample):
    """(hand, weapon) at a sample between the track's keys: eased, accelerating into a contact."""
    b = next((k for k in keys if k[0] >= sample), keys[-1])
    a = next((k for k in reversed(keys) if k[0] <= sample), keys[0])
    if a[0] == b[0]:
        return a[1], a[2]
    t = (sample - a[0]) / (b[0] - a[0])
    t = t * t if b[3] else t * t * (3 - 2 * t)
    return [p + (q - p) * t for p, q in zip(a[1], b[1])], _swing(a[2], b[2], t)


def contact(family, poses, limbs, sides):
    """The sample a retargeted strike lands on: the end of the hands' fastest run (the samples
    around the fastest one that move at half its speed or more)."""
    tips = [[P.joints(family, p)[limbs[s][1]][1] for s in sides or "LR"] for p in poses]
    speed = [0.0] + [max(math.dist(a, b) for a, b in zip(now, then)) for then, now in zip(tips, tips[1:])]
    peak = speed.index(max(speed))
    while peak + 1 < len(speed) and speed[peak + 1] >= 0.5 * max(speed):
        peak += 1
    return peak


def contact_free(family, poses):
    """True when a clip has no forward move of the body to hang a head snap on (it stands still)."""
    lifts = [P.pad(p.get("root", ()))[3] for p in poses]
    return max(lifts) - min(lifts) < 0.02 * RF.top(family)


def _free_arm(family, pose, limb):
    """The arm that does not strike keeps the reference's swing, drawn in from KayKit's open stance."""
    js = P.joints(family, pose)
    out = {}
    for bone, bend in zip(limb, (1.0, NARROW)):
        h, t = js[bone]
        out[bone] = [(t[0] - h[0]) * NARROW, (t[1] - h[1]) * bend, t[2] - h[2]]
    return out


def _second_hand(family, pose, limb, side, main, w):
    """A two-handed grip: the other hand goes to the shaft, below the main hand."""
    shoulder, upper, fore, _, _ = _limb(family, pose, limb)
    grip = _limb(family, pose, main)[3]
    target = [grip[i] - OFF_GRIP * fore * w[i] for i in range(3)]
    bend = [0.5 if side == "L" else -0.5, 0.3, -1.0]
    elbow, end = P.two_bone(shoulder, target, upper, fore, bend)
    return {limb[0]: [elbow[i] - shoulder[i] for i in range(3)], limb[1]: [end[i] - elbow[i] for i in range(3)]}


def _strike_arm(family, pose, limb, blade, key, prev, axis=None, own=None, face=None):
    """repose targets of a striking arm for a key (hand, weapon), and its forearm direction. `own` (_own): the arm is
    solved as the UNIT's, whose bones lie elsewhere in the family's frames than the family's own (a rider's arm is
    modelled raised, the weapon ahead; the family's hangs). Solved on the family's arm and re-keyed as turns
    (hand_unit._as_family), the blade pointed as keyed but the wrist landed up to 0.8 m from its key (a hand keyed out
    at the side ended over the head, the blade through the helmet)."""
    shoulder, upper, fore, _, _ = _limb(family, pose, limb)
    hand, w = key
    b = P.unit(blade or axis or (0.0, 1.0, 0.0))
    target = [shoulder[i] + hand[i] * (upper + fore) for i in range(3)]
    if own:
        line_u, line_f, len_u, len_f = _own(own, upper + fore)
        up, f = reach(shoulder, len_u, len_f, b, target, w, prev, line_f, face)
        return {limb[0]: ((line_u, up), (line_u, up)), limb[1]: ((b, w), (line_f, f))}, f
    up, f = reach(shoulder, upper, fore, b, target, w, prev, face=face)
    return {limb[0]: up, limb[1]: ((b, w), ((0.0, 1.0, 0.0), f))}, f


COCK = 0.75         # forearm lengths the front hand is drawn back along the stock to span a crossbow


def cocked(family, poses, limbs, grip, hit, beats):
    """The poses with the hand that does NOT hold the weapon (a crossbow's front hand) drawn straight back toward the
    body and returned, over `beats` (samples after `hit`: leaves, back, still back, home): the string is spanned
    before the next bolt is on it. The elbow keeps its side, so the pose is the stance's at both ends."""
    main = hands({"hands": "one"}, {s: b for s, b in (grip or {}).items() if not s.startswith("axis.")})[1]
    limb = limbs["L" if main == "R" else "R"]
    out = []
    for i, pose in enumerate(poses):
        share = _ramp(i, *(hit + b for b in beats))
        if share > 0.0:
            shoulder, upper, fore, wrist, _ = _limb(family, pose, limb)
            elbow = P.joints(family, pose)[limb[0]][1]
            target = [wrist[0], wrist[1] + share * COCK * fore, wrist[2]]
            knee, end = P.two_bone(shoulder, target, upper, fore, [elbow[k] - shoulder[k] for k in range(3)])
            pose = P.repose(family, pose, {limb[0]: [knee[k] - shoulder[k] for k in range(3)], limb[1]: [end[k] - knee[k] for k in range(3)]})
        out.append(pose)
    return out


def _ramp(i, up, on, off, down):
    """0 before `up`, 1 from `on` to `off`, 0 from `down`: linear between."""
    if i <= up or i >= down:
        return 0.0
    return min(1.0, (i - up) / max(on - up, 1e-9), (down - i) / max(down - off, 1e-9))


def _on_line(shoulder, upper, fore, target, line):
    """(elbow, wrist) with the forearm along `line` and the wrist ON the line through `target`: the target slid back
    along the line until the elbow, a forearm behind it, is an upper arm from the shoulder (the rear of the two places
    where that holds: the other is the arm at full stretch). A line that passes farther from the shoulder than the
    upper arm is long: the elbow at its nearest to the line, the forearm parallel to it."""
    back = [target[i] - fore * line[i] - shoulder[i] for i in range(3)]
    along = sum(p * q for p, q in zip(back, line))
    foot = [back[i] - along * line[i] for i in range(3)]        # from the shoulder to the elbow's line, square to it
    off = sum(c * c for c in foot)
    if off < upper * upper:
        elbow = [shoulder[i] + foot[i] - math.sqrt(upper * upper - off) * line[i] for i in range(3)]
    else:
        elbow = [shoulder[i] + upper * c for i, c in enumerate(P.unit(foot))]
    return elbow, [elbow[i] + fore * line[i] for i in range(3)]


def _nocked(family, pose, limb, grip, key, prev, axis, own, drawn):
    """repose targets of a bow's string arm (the other hand of a "pair"), and its forearm direction. The hand holds
    nothing and what must read is WHERE it is: out at the bow, then back along the arrow to the cheek. _strike_arm
    serves the weapon first (it lays the forearm along the key's line and sends the elbow after the wrist: an arm the
    line does not fit stays at full stretch until the target is almost home, so a draw of three samples showed in one,
    and a unit whose forearm is modelled folded, n023's with a tablet on it, kept its hand ahead of the chest). Here
    the wrist goes where the key puts it, the elbow behind it toward the line from `grip`, the bow hand's wrist; and
    at the full draw (`drawn`, 0..1) the forearm lies ON that line (_on_line: the wrist slides back along the arrow
    to where the arm's lengths allow it). `own` (0..1) blends from the stance, which is _strike_arm's."""
    shoulder, upper, fore, _, _ = _limb(family, pose, limb)
    hand, w = key
    b = P.unit(axis or (0.0, 1.0, 0.0))
    target = [shoulder[i] + hand[i] * (upper + fore) for i in range(3)]
    back = P.unit([target[i] - grip[i] for i in range(3)])
    elbow, wrist = P.two_bone(shoulder, target, upper, fore, [back[0], back[1], back[2] + ELBOW_UP])
    if drawn > 0.0:
        laid = _on_line(shoulder, upper, fore, target, [-c for c in back])
        elbow, wrist = ([p + (q - p) * drawn for p, q in zip(*pair)] for pair in zip((elbow, wrist), laid))
    reached = P.unit([wrist[i] - elbow[i] for i in range(3)])
    line = P.unit([w[i] + (reached[i] - w[i]) * own for i in range(3)])
    up, f = reach(shoulder, upper, fore, b, target, line, prev)
    up = P.unit([up[i] + ((elbow[i] - shoulder[i]) / upper - up[i]) * own for i in range(3)])
    return {limb[0]: up, limb[1]: ((b, line), ((0.0, 1.0, 0.0), f))}, f


def _free(family, pose, spec, limbs, side, main, tracks, i, idle):
    """Targets (or posed values) of an arm that does not strike: on the shaft for a two-handed
    grip, standing as in the idle for a beast's foreleg, else the reference's swing drawn in."""
    if spec["hands"] == "two":
        return _second_hand(family, pose, limbs[side], side, limbs[main], at(tracks[main], i)[1])
    if spec["hands"] in ("off", "free", "cast") or spec.get("free") == "stance" or not limbs[side][0].endswith(("arm.L", "arm.R")):
        return None             # the weapon arm of a shield bash waits in the stance: the shield is the strike
    return _free_arm(family, pose, limbs[side])


def arms(family, poses, spec, grip, idle, limbs, soft=1.0):
    """(poses with the arms keyed for the strike, contact sample). `poses` are the reference's
    (already mirrored for a left-handed grip), `idle` the stance pose the arms start from and
    return to, `limbs` {side: (upper bone, fore bone)}. Unless the strike names its contacts the
    clip starts LEAD samples before the contact: the game starts a swing when the hit lands, so
    the wind-up is the clip's first frames."""
    # "axis.L"/"axis.R": where a bare forearm of the unit points at rest, in the family's forearm frame (hand_unit:
    # a unit's arm is modelled where its sheet draws it, and a bare hand strikes along the unit's forearm, not the family's)
    axis = {k[-1]: v for k, v in (grip or {}).items() if k.startswith("axis.")}
    # "own.L"/"own.R": the unit's own arm (_own), for the strikes where no other hand follows the family's wrist;
    # "limb.L"/"limb.R" (every standing arm) the same, for a strike that asks for it ("own": a staff caster's aim and
    # cast, whose hand keys landed a forearm short of where they were keyed on an arm modelled bent to carry a staff)
    arm = {k[-1]: v for k, v in (grip or {}).items() if k.startswith("limb.") and spec.get("own")}
    arm.update({k[-1]: v for k, v in (grip or {}).items() if k.startswith("own.")})
    arm = arm if spec["hands"] not in ("two", "pair") or spec.get("own") else {}
    # "face.L"/"face.R": that side's weapon has a face and keeps its roll (reach `face`; hand_unit.build(faced=True))
    faced = {k[-1] for k in (grip or {}) if k.startswith("face.")}
    grip = {k: v for k, v in (grip or {}).items() if not k.startswith(("axis.", "own.", "face.", "limb."))}
    still = {s for s, b in grip.items() if _still(b)}
    sides, main = hands(spec, grip)     # before _moving: a cast leaves an arm the grip holds still alone (n01O's cleaver)
    grip = _moving(grip)
    lead = spec.get("lead", LEAD)
    if "contacts" not in spec:
        hit = min(max(contact(family, poses, limbs, sides), lead), len(poses) - 4)
        poses, contacts = poses[hit - lead:], (lead,)
    else:
        contacts = spec["contacts"]
    if spec.get("cut"):
        poses = poses[:contacts[-1] + spec.get("tail", TAIL) + 1]
    riding = limbs["R"][0].startswith("rider.")
    held = {s: None if spec["hands"] == "pair" and s != main else grip.get(s) for s in "LR"}
    tracks = {s: track(spec, keys_for(spec, held[s], riding, spec["hands"] == "pair" and s != main), contacts, len(poses),
                       stance(family, idle, limbs[s], held[s], axis.get(s), arm.get(s)), s, soft) for s in sides}
    # "faced" in the strike: every held weapon keeps its roll as if the unit had asked (the own-arm solve of a hoisted or
    # thrown weapon otherwise came home on the other branch of the elbow: forearm turned 150 degrees off its stance)
    face = {s: (tracks[s][0][2], _forearm(family, idle, limbs[s], arm.get(s))) for s in sides
            if (s in faced or spec.get("faced")) and held[s]}
    # "open": the hand that holds nothing is keyed too, on those keys (a staff caster's empty hand opens at the target);
    # not a hand the unit keeps still, nor one the role holds (free "stance")
    opened = tuple(s for s in "LR" if "open" in spec and s not in sides and s not in still and not grip.get(s)
                   and spec.get("free") != "stance")
    tracks.update({s: track(spec, spec["open"], contacts, len(poses), stance(family, idle, limbs[s], None, axis.get(s), arm.get(s)),
                            s, soft) for s in opened})
    out, prev = [], {}
    c, pair = contacts[0], spec["hands"] == "pair"
    for i, pose in enumerate(poses):
        for side in sides + opened:
            if pair and side != main:       # the string hand: after the bow arm, whose wrist it aims at
                own = _ramp(i, c - lead, c - lead + 2, c + FOLLOW, c + spec.get("tail", TAIL))
                targets, prev[side] = _nocked(family, pose, limbs[side], _limb(family, pose, limbs[main])[3],
                                              at(tracks[side], i), prev.get(side), axis.get(side), own,
                                              _ramp(i, *(c + a for a in DRAWN)) ** 2)
            else:
                targets, prev[side] = _strike_arm(family, pose, limbs[side], held[side], at(tracks[side], i),
                                                  prev.get(side), axis.get(side), arm.get(side), face.get(side))
            pose = P.repose(family, pose, targets)
        for side in set("LR") - set(sides) - set(opened):
            free = None if side in still else _free(family, pose, spec, limbs, side, main, tracks, i, idle)
            pose = P.repose(family, pose, free) if free else {**pose, **{b: P.pad(idle.get(b, ())) for b in limbs[side]}}
        out.append(pose)
    return out, contacts[0]
