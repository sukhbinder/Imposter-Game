from PIL import Image

def create_pwa_icon(size, color, output_path):
    """Creates a simple, solid-colored PWA icon."""
    img = Image.new('RGB', (size, size), color)
    img.save(output_path)

if __name__ == "__main__":
    # Create a 192x192 icon
    create_pwa_icon(192, '#007bff', 'icon-192.png')

    # Create a 512x512 icon
    create_pwa_icon(512, '#007bff', 'icon-512.png')
