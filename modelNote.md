# Model Note

| Item              | Selection                                                                                          |
| ----------------- | -------------------------------------------------------------------------------------------------- |
| Ollama model name | `qwen2.5:3b`                                                                                       |
| Choosen Category  | Chat model                                                                                         |
| Source            | Ollama Library                                                                                     |
| Setup method      | Reused the existing local Ollama installation. On a fresh machine, run `ollama pull qwen2.5:3b`.   |
| Project use       | The Gradio app sends prompts to local Ollama and instructs the model to generate Python functions. |

The project uses the exact model tag `qwen2.5:3b` in `app/main.py`. Run
`ollama list` to verify that the tag is installed.
