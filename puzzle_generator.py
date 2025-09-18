import os
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF

def create_puzzle_image(puzzle_lines, output_path):
    # Assume puzzle_lines is a list of 4 strings, each with 4 characters
    cell_size = 100
    img_size = (4 * cell_size, 4 * cell_size)
    img = Image.new('RGB', img_size, color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to load a font, fallback to default
    try:
        font = ImageFont.truetype("arial.ttf", 60)
    except:
        font = ImageFont.load_default()
    
    for row in range(4):
        for col in range(4):
            x1 = col * cell_size
            y1 = row * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            draw.rectangle([x1, y1, x2, y2], outline='black', width=2)
            
            char = puzzle_lines[row][col]
            if char != '.':
                # Center the letter
                bbox = draw.textbbox((0, 0), char, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                x = x1 + (cell_size - text_width) // 2
                y = y1 + (cell_size - text_height) // 2
                draw.text((x, y), char, fill='black', font=font)
            else:
                # Draw a dot
                dot_radius = 10
                x = x1 + cell_size // 2
                y = y1 + cell_size // 2
                draw.ellipse([x - dot_radius, y - dot_radius, x + dot_radius, y + dot_radius], fill='black')
    
    img.save(output_path)

def create_pdf_from_images(image_paths, output_pdf):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    images_per_page = 6
    img_width = 50  # mm, adjust as needed
    img_height = 50  # mm
    
    for i in range(0, len(image_paths), images_per_page):
        pdf.add_page()
        for j in range(images_per_page):
            if i + j < len(image_paths):
                x = (j % 3) * (img_width + 10) + 10
                y = (j // 3) * (img_height + 10) + 10
                pdf.image(image_paths[i + j], x=x, y=y, w=img_width, h=img_height)
    
    pdf.output(output_pdf)

def main():
    input_file = 'puzzles.txt'  # Path to your puzzle file
    output_dir = 'puzzle_images'
    pdf_output = 'puzzles.pdf'
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    image_paths = []
    with open(input_file, 'r') as f:
        lines = f.readlines()
    
    puzzle = []
    puzzle_count = 0
    for line in lines:
        line = line.strip()
        if line:  # Non-empty line
            puzzle.append(line)
        else:  # Blank line, process puzzle
            if len(puzzle) == 4:
                puzzle_count += 1
                img_path = os.path.join(output_dir, f'puzzle_{puzzle_count}.png')
                create_puzzle_image(puzzle, img_path)
                image_paths.append(img_path)
            puzzle = []
    
    # Process last puzzle if no trailing blank line
    if len(puzzle) == 4:
        puzzle_count += 1
        img_path = os.path.join(output_dir, f'puzzle_{puzzle_count}.png')
        create_puzzle_image(puzzle, img_path)
        image_paths.append(img_path)
    
    create_pdf_from_images(image_paths, pdf_output)
    print(f"Generated {puzzle_count} puzzle images and PDF.")

if __name__ == "__main__":
    main()