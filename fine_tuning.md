# Fine-Tuning Approach (Simulated)

## Objective
To improve tool-calling accuracy and domain-specific understanding for inventory queries.

## Approach
Due to time constraints, full LoRA/QLoRA fine-tuning was not performed.

Instead, the system simulates fine-tuned behavior using:
- Structured prompting
- Controlled tool-calling schemas
- Domain-specific instruction design

## Hypothetical Dataset
The dataset would consist of:
- Natural language queries mapped to structured tool outputs

Examples:
- "check stock laptop" → {"action": "check_stock", "product": "laptop"}
- "low stock items" → {"action": "low_stock"}
- "show all products" → {"action": "get_all_products"}

## Planned Fine-Tuning Setup
- Model: Llama / Mistral
- Method: LoRA / QLoRA
- Objective: Text-to-tool or text-to-SQL mapping

## Training Strategy
- Supervised fine-tuning on structured JSON outputs
- Loss Function: Cross-entropy
- Evaluation Metric: Tool selection accuracy

## Future Work
- Create real dataset
- Perform LoRA fine-tuning
- Improve reasoning and multi-step planning