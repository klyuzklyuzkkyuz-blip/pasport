import torch
from diffusers import StableDiffusionPipeline
import argparse
import os

def generate_image(prompt, negative_prompt, output_path, model_id="runwayml/stable-diffusion-v1-5"):
    """
    Generates an image using Stable Diffusion and saves it to a file.
    Note: Requires a GPU and 'diffusers', 'transformers', 'accelerate' libraries.
    """
    print(f"Loading model: {model_id}...")

    # Check for CUDA availability
    device = "cuda" if torch.cuda.is_available() else "cpu"

    if device == "cpu":
        print("WARNING: CUDA not found. Running on CPU will be extremely slow.")
        pipe = StableDiffusionPipeline.from_pretrained(model_id)
    else:
        # Use float16 for GPU to save memory
        pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float16)

    pipe = pipe.to(device)

    print(f"Generating image for prompt: {prompt}")
    image = pipe(prompt=prompt, negative_prompt=negative_prompt).images[0]

    image.save(output_path)
    print(f"Image saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate images using Stable Diffusion.")
    parser.add_argument("--prompt", type=str, required=True, help="The prompt for image generation.")
    parser.add_argument("--negative_prompt", type=str, default="", help="The negative prompt for image generation.")
    parser.add_argument("--output", type=str, default="output.png", help="Output file path.")
    parser.add_argument("--model", type=str, default="runwayml/stable-diffusion-v1-5", help="HuggingFace model ID.")

    args = parser.parse_args()

    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    try:
        generate_image(args.prompt, args.negative_prompt, args.output, args.model)
    except Exception as e:
        print(f"Error during generation: {e}")
        print("\nMake sure you have installed the required libraries:")
        print("pip install diffusers transformers accelerate torch")
