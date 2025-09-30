import json
import openai
API_KEY = "gfagatwetqtrqervdteter2rg"  
MODEL_BASE = "qwen-2.5-mini"     
TRAIN_JSONL = "click_qwen_multilevel_upgraded.jsonl"

openai.api_key = API_KEY

def load_training_data(jsonl_file):
    dataset = []
    with open(jsonl_file, "r", encoding="utf-8") as f:
        for line in f:
            sample = json.loads(line)
            user_msg = sample["messages"][1]["content"]
            assistant_msg = sample["messages"][2]["content"]
         
            prompt = f"{user_msg}\n\n"
            completion = f"{assistant_msg} END\n"
            dataset.append({"prompt": prompt, "completion": completion})
    return dataset

def save_openai_jsonl(data, output_file):
    with open(output_file, "w", encoding="utf-8") as f:
        for entry in data:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    print("加载训练数据...")
    training_data = load_training_data(TRAIN_JSONL)
    openai_jsonl_path = "click_qwen_openai_format.jsonl"
    save_openai_jsonl(training_data, openai_jsonl_path)
    print(f"已生成 OpenAI 微调 JSONL: {openai_jsonl_path}, 样本数: {len(training_data)}")


    print("开始上传微调任务...")
    response = openai.FineTune.create(
        training_file=openai_jsonl_path,
        model=MODEL_BASE,
        suffix="click-qwen-finetune",
        n_epochs=3,              
        batch_size=8             
    )
    print("微调任务已创建:")
    print(json.dumps(response, indent=2, ensure_ascii=False))
