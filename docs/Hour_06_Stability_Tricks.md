# Hour 6: The 7 Tricks That Make Transformers Trainable

**Live ablations**:
- Remove residual → NaN in 4 steps
- Post-Norm → explodes at depth 32
- ReLU → dead neurons
- No warmup → spike +1000

**2025 block**: Pre-Norm + Residual + SwiGLU + RoPE

**Takeaway**: The block is solved. Forever.
