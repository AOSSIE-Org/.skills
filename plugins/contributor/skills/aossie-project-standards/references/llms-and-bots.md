# Language models and bots: LLM-01 to LLM-06, BOT-01

## Language models

Publish a small sample model early. It proves that the whole pipeline works: data, training,
evaluation, export, publication. The final model then follows the same path.

- **Accounts:** ask the admins on Discord for access to AOSSIE's accounts on Hugging Face and
  Ollama. Never commit tokens.
- **Releases (LLM-01, LLM-04; mature only):** GitHub limits each release file to 2 GiB. Split larger
  models, publish checksums, and explain how to join the parts. Do not commit weights to the repo.
- **Hugging Face (LLM-02, LLM-05):** use `safetensors`. The model card states the base model, data and
  their licences, training procedure, evaluation results, intended use, limits and the commit that
  produced it. Mark samples clearly as samples.
- **Ollama (LLM-03, LLM-06):** convert to GGUF, write a `Modelfile` with the correct chat template, and
  test with `ollama pull` and `ollama run` on another machine.
- **Licences:** check that the base model and the data allow publication under the chosen licence.
- **Reproducibility:** fixed seeds, pinned versions, and one documented command per step.

## Bots

- **BOT-01:** test on a server of your own first. Then the contributor asks AOSSIE's admins on
  Discord to add the bot, with a list of the permissions it needs and why. Ask for the fewest
  possible, never Administrator.
- The token comes from the environment. Explain in the README how to run the bot and who runs it.
- Bots read text by strangers: treat messages as data, limit mentions (no `@everyone`) and rate, and
  say which messages are stored or sent to an AI service.
