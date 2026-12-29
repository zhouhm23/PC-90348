# Official result

Mean simulated horizontal displacement over the ten public releases was **84.680943667 m**, versus **77.887779822 m** for the reference. The gain was **6.793163844 m**. The paired two-sided Student interval with nine degrees of freedom was **[0.985596, 12.600731] m**. Both entries were ranked and eligible. G02 clears both tie tests, with no claim of global optimality. See distances.csv, verdict.txt and both ranking.json files. The advisory fraction outside model validity averaged zero. The result is specific to the fixed public simulation.

# G02 | V-Wing setting 01

[Physics Commons PC-90348](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90348), Fluid dynamics. The claim is a feasible improvement over the specified 77.888 m score under evaluator v1.0. It carries no claim of global optimality or measured physical range.

## The model and its single submitted setting

I used the V-Wing family from [yuema137’s paper airplane challenge](https://github.com/yuema137/paper-airplane-challenge/blob/3b1ea312e522d20b06265104881b518edf483f76/docs/inputs/v-25.json) and the [Physics Commons audit](https://gist.github.com/Schuture/c0d42abecb21d8449e9fd6088159f61f) by Schuture. The reference is the audit file design-v1-vwing-v-25-731-0015.json, included as reference.json. Its fold lengths, root angle and offset are retained. The principal change is to increase each wing's dihedral from 0.1779454° to 0.235°. The launch angles are rounded to the values below. The design and launch are fixed across all ten draws.

| Adjustable parameter | Setting 01 in g02.json |
|---|---:|
| Retained length | 210.3523923 mm |
| Nose turnback | 52.3986407 mm |
| Wing root slope angle | 7.1464633° |
| Wing root offset at nose | 0.1032295 mm |
| Dihedral of each wing | 0.235° |
| Speed | 40 m/s |
| Velocity elevation | 25.68° |
| Nose up | 31.609° |
| Roll, heading, angular rates | zero |

The simulated centre of mass is released 1.5 m above the ground. The speed is the numerical ceiling. For a physical paper prototype use a gentle hand launch in open space. The submillimetre settings specify an ideal rigid model. Crease thickness and elastic deformation can easily mask such a small change.

## Illustrated folding instructions

![Six folding stages](folds.png)

Start with a 210 × 297 mm A4 sheet, 80 g/m² and 0.110 mm thick. Set the front short edge at the left of the drawing. Measure x along the long side toward the tail and y across the width from the midline. The positive y half is the upper half of the drawing, called sheet/right by the verifier. Keep track of the original halves when the layers overlap. Use no added material.

1. Cut straight across the full width at x = 210.3523923 mm. Discard the tail strip measuring 86.6476077 mm along x. Fold the upper half over the lower along y = 0, then open it. This makes a reference crease only.
2. Fold the two leading corners inward along y = ±x, moving every layer outside the diagonals on its corresponding half. Both original front corners arrive at x = 105 mm on the centreline.
3. On the folded stack crease across x = 52.3986407 mm. Turn everything in front of that line back 180° toward the tail, including the hidden layers on both halves. The old nose reaches x = 104.7972814 mm. The crease is now the leading edge.
4. Through the new nose midpoint draw the second diagonals y = ±(x − 52.3986407 mm). Fold each outer packet fully inward. Include all current layers on the outside of its diagonal belonging to that original half. The audit splits each moving packet into four material regions.
5. Close along the lengthwise midline, taking the original upper half under the other half. Stand the packet with its spine at the bottom. These actions correspond to the −180° centre close and −90° rigid rotation. The latter creates no crease.
6. On the side view mark the line z = 0.1032295 mm + (x − 52.3986407 mm) tan(7.1464633°), measured upward from the spine. Open the material above this line on each side outward by 89.765°, keeping the strip below as a keel. Each moved wing includes eight material regions on its original half. The final rigid pose levels the wing root by rotating the entire plane 7.1464633° about the transverse axis. This is a change of orientation only.

The diagram uses the actual triangulated material map. The fold replay checks all 91 final vertex coordinates against the submitted design. Ideal coplanar overlaps are represented by the model. All retained layers count toward inertia. Exact operations and region selections are in g02.json.

## Verify

Use an unmodified LF checkout of [commit 3b1ea31](https://github.com/yuema137/paper-airplane-challenge/tree/3b1ea312e522d20b06265104881b518edf483f76). Set PLANE_SRC to its absolute directory. Use Python 3.12 with the exact packages in kit/requirements.txt. From this folder run the following commands.

    python folds.py
    python verify.py

The latter rechecks all four blocks of five using the pinned ranking audit and its check_trials.py, runs both shape checks and verifies the paired rule. To regenerate the trajectories use fresh directories in a separate copy of the materials.

    python parallel.py reference.json baseline
    python parallel.py g02.json candidate
    python verify.py

The parallel driver distributes independent release indices. It uses the unmodified official draws and ReplaySession. The sequential alternative is tools/ranking.py evaluate with the same source JSON and a fresh output directory. The exploratory accelerated code was used only for screening. The ten public draws were used for tuning, so the paired interval is the stipulated comparison rule and should not be treated as out-of-sample evidence.

