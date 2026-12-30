"""Runs minimal PyTorch and TensorFlow forward passes to compare core deep-learning basics."""

from __future__ import annotations


def run_pytorch_demo() -> None:
    try:
        import torch
        import torch.nn as nn
    except ImportError:
        print("[PyTorch] Not installed. Install with: pip install torch")
        return

    model = nn.Sequential(
        nn.Linear(4, 8),
        nn.ReLU(),
        nn.Linear(8, 3),
    )
    x = torch.tensor([[0.2, 0.4, 0.6, 0.8]], dtype=torch.float32)
    y = model(x)

    total_params = sum(param.numel() for param in model.parameters())
    print("[PyTorch] Forward pass output:", y.detach().numpy().round(4).tolist())
    print(f"[PyTorch] Total trainable parameters: {total_params}")


def run_tensorflow_demo() -> None:
    try:
        import tensorflow as tf
    except ImportError:
        print("[TensorFlow] Not installed. Install with: pip install tensorflow")
        return

    model = tf.keras.Sequential(
        [
            tf.keras.layers.Dense(8, activation="relu", input_shape=(4,)),
            tf.keras.layers.Dense(3),
        ]
    )
    x = tf.constant([[0.2, 0.4, 0.6, 0.8]], dtype=tf.float32)
    y = model(x)

    total_params = model.count_params()
    print("[TensorFlow] Forward pass output:", y.numpy().round(4).tolist())
    print(f"[TensorFlow] Total trainable parameters: {total_params}")


def main() -> None:
    print("=== PyTorch refresh ===")
    run_pytorch_demo()
    print("\n=== TensorFlow refresh ===")
    run_tensorflow_demo()


if __name__ == "__main__":
    main()
