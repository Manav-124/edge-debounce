# edge-debounce

Replay noisy GPIO traces and extract stable transitions.

## Run locally

Python 3.10+ · standard library only. Run these commands from this folder.

```sh
python3 lab.py
python3 lab.py --test
```

## Try a different input

Save this synthetic example as `capture.json`, change a value and run `python3 lab.py capture.json`.

```json
{
  "hold_ms": 5,
  "samples": [
    [
      0,
      0
    ],
    [
      1,
      1
    ],
    [
      2,
      0
    ],
    [
      3,
      1
    ],
    [
      8,
      1
    ],
    [
      10,
      0
    ],
    [
      16,
      0
    ]
  ]
}
```

## Reference output

```json
{
  "transitions": [
    [
      8,
      1
    ],
    [
      16,
      0
    ]
  ],
  "final": 0
}
```

Pairs are [time in ms, logic level]. The first sample sets the initial state. Changes are confirmed at the first qualifying observation. Unobserved glitches are invisible.

[Read the implementation and checks](lab.py) · [Portfolio](https://github.com/Manav-124)

AI-assisted software demo with synthetic inputs. No hardware measurements were used.
