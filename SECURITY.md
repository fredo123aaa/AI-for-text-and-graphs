# Credentials

The preference-training notebook reads `WANDB_API_KEY` from the environment.
Set it privately in your shell, notebook secret store, or environment manager.
Never paste credentials into notebook source, outputs, configuration committed to
Git, screenshots, or issue reports.

A W&B credential was previously committed. Its owner must revoke it in W&B and
replace it before running the experiments. Removing the value from the current
branch does not revoke it or remove historical copies. Coordinate any Git-history
rewrite with collaborators after revocation; this patch does not rewrite history.

Clear notebook outputs before committing. `.env` files and local W&B run files
are ignored. A fresh execution intentionally stops if `WANDB_API_KEY` is missing.
