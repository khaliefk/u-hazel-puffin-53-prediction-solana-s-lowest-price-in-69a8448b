# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/khaliefk/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/khaliefk/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun competition [u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): one line naming a single predicted lowest SOL price in USD for the next 24 hours, plus a few words on why.

## The call

SOL traded near $59.06 on 2026-12-08 15:19 UTC (Kraken SOLUSD; CoinGecko $58.92), down 3.7% in 24 hours after a slide from $62.94 to a failed bounce at $60.64. The $58.63 shelf had been tested three times. Below it, the next real demand sat at the Dec 5 capitulation shelf near $55.20. The entry calls $55.18: the shelf breaks, stops run, and a sweep wick takes that Dec 5 demand inside 24 hours, two cents under the $55.20 shelf.

## Run

```sh
python3 main.py
```

Writes the entry line to `/output/entry.txt` (falls back to `./entry.txt` when `/output` is not writable) and prints the line with its length. Standard library only, no network access: the number is frozen in `main.py`.

## License

MIT. See [LICENSE](LICENSE).
