import os

hours = [
    ("Hour_01_Why_LLMs_Are_Not_Magic.md", """# Hour 1: Why LLMs Feel Magic — And Why They're Not\n\n[Full slide deck content from our conversation]\n\nKey takeaway: It's just next-token prediction at scale."""),
    ("Hour_02_60_Years_of_Pain.md", """# Hour 2: 60 Years of Pain — Why Everything Before 2017 Failed\n\nELIZA → RNN → LSTM → 2017 Transformer paper drop\n\nLive demos: ELIZA vs GPT-2"""),
    ("Hour_03_Words_to_Numbers.md", """# Hour 3: From Words to Numbers — The Embedding Revolution\n\nOne-hot → Word2Vec → Modern LLM embeddings\n\nLive: king − man + woman = queen"""),
    ("Hour_04_Entropy_One_True_Loss.md", """# Hour 4: The Single Equation That Rules Every LLM\n\n−log P(next token)\n\nLive cross-entropy calculation"""),
    ("Hour_05_Backpropagation.md", """# Hour 5: Backpropagation from Scratch (NumPy)\n\nMicrograd vs PyTorch"""),
    ("Hour_06_Stability_Tricks.md", """# Hour 6: The 7 Tricks That Make Transformers Trainable\n\nPre-Norm, SwiGLU, RoPE"""),
    ("Hour_07_Tokenization.md", """# Hour 7: Tokenization — The Silent 20% of Performance\n\nBPE vs Unigram vs 2025 winner"""),
    ("Hour_08_Build_Your_Tokenizer.md", """# Hour 8: [PRACTICAL] Build a Frontier Tokenizer\n\n128k vocab, beats Llama-3.1"""),
    ("Hour_09_Attention_Is_All_You_Need.md", """# Hour 9: "Attention is All You Need" — Paper Surgery"""),
    ("Hour_10_Self_Attention_NumPy.md", """# Hour 10: Self-Attention from Absolute Scratch (NumPy only)"""),
    ("Hour_11_Multi_Head_Attention.md", """# Hour 11: Why 96 Heads Exist — Llama-3.1-405B Case Study"""),
    ("Hour_12_Positional_Encoding.md", """# Hour 12: Positional Encoding — RoPE Is The Final Boss"""),
    ("Hour_13_Final_Transformer_Block.md", """# Hour 13: The Final 2025 Transformer Block"""),
    ("Hour_14_Build_Your_GPT.md", """# Hour 14: [PRACTICAL] Code Your Own 124M→1.5B GPT"""),
    ("Hour_15_Generation_Strategies.md", """# Hour 15: Generation Is 50% of User Experience"""),
    ("Hour_16_vLLM_Inference.md", """# Hour 16: [PRACTICAL] Full Inference Pipeline + vLLM"""),
    ("Hour_17_Next_Token_Prediction.md", """# Hour 17: Next-Token Prediction at Planet Scale"""),
    ("Hour_18_Data_Curation.md", """# Hour 18: Data Curation — The Secret Sauce of 2025"""),
    ("Hour_19_Scaling_Laws.md", """# Hour 19: Scaling Laws — Kaplan → Chinchilla → 2025"""),
    ("Hour_20_Compute_Optimal_Training.md", """# Hour 20: Compute-Optimal Training & $10k Budgeting"""),
    ("Hour_21_Distributed_Training.md", """# Hour 21: Distributed Training 101 — FSDP, ZeRO-3"""),
    ("Hour_22_Advanced_Optimizers.md", """# Hour 22: AdamW → Lion → Muon"""),
    ("Hour_23_Stability_Tricks.md", """# Hour 23: Stability Tricks — BF16, Clipping, μP"""),
    ("Hour_24_1B_Pretraining.md", """# Hour 24: [PRACTICAL] Launch a 1B Pretraining Run"""),
    ("Hour_25_SFT.md", """# Hour 25: Supervised Fine-Tuning (SFT)"""),
    ("Hour_26_LoRA.md", """# Hour 26: LoRA — Low-Rank Adaptation Theory"""),
    ("Hour_27_QLoRA.md", """# Hour 27: QLoRA — 70B on One GPU"""),
    ("Hour_28_Advanced_PEFT.md", """# Hour 28: DoRA · MoRA · ReFT"""),
    ("Hour_29_Merging.md", """# Hour 29: Merging & Ensembling — The Open-Source Superpower"""),
    ("Hour_30_Fine_Tuning_Datasets.md", """# Hour 30: Fine-Tuning Datasets — Quality over Quantity"""),
    ("Hour_31_Evaluation.md", """# Hour 31: Evaluation During Fine-Tuning — Red Flags"""),
    ("Hour_32_Domain_Expert.md", """# Hour 32: [CAPSTONE] Build a Domain Expert Model"""),
    ("Hour_33_Alignment_Problem.md", """# Hour 33: The Alignment Problem — Why SFT Isn't Enough"""),
    ("Hour_34_Preference_Data.md", """# Hour 34: Preference Data — The New Oil"""),
    ("Hour_35_Reward_Modeling.md", """# Hour 35: Reward Modeling — Teaching Models to Grade"""),
    ("Hour_36_PPO_to_DPO.md", """# Hour 36: PPO → DPO — The Death of RLHF"""),
    ("Hour_37_Post_DPO_Zoo.md", """# Hour 37: KTO · SimPO · ORPO — The 2025 Winners"""),
    ("Hour_38_Constitutional_AI.md", """# Hour 38: Constitutional AI — Claude’s Soul"""),
    ("Hour_39_7B_Capstone.md", """# Hour 39: [CAPSTONE] Build Your Aligned 7B Model"""),
    ("Hour_40_Deployment.md", """# Hour 40: The Aligned 7B God — Deployment & Certification"""),
]

for filename, content in hours:
    path = f"docs/{filename}"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {path}")

print("All 40 hours generated!")