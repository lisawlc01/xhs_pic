import sys
import os
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

# --- Constants ---
PROJECT_ROOT = Path(__file__).parent.parent
OUTPUT_DIR = PROJECT_ROOT / 'output'

# --- Template/CSS paths for Image 1 ---
TEMPLATE_FILE_1 = PROJECT_ROOT / 'templates' / 'template.html'
VIEWPORT_SIZE_1 = {'width': 800, 'height': 1660} # From previous setup

# --- Template/CSS paths for Image 2 & 3 ---
TEMPLATE_FILE_SIMPLE = PROJECT_ROOT / 'templates' / 'template_simple.html'

# --- Template/CSS paths for Image 4 ---
TEMPLATE_FILE_4 = PROJECT_ROOT / 'templates' / 'template_image4.html'
VIEWPORT_SIZE_4 = {'width': 665, 'height': 1182} # Corrected dimensions for Image 4

def generate_image(browser, template_path, top_green_text, speaker_name, sop_title, follow_text, follow_subtext, output_filename, viewport_size):
    page = browser.new_page()
    page.set_viewport_size(viewport_size)

    # Load the template file directly
    page.goto(template_path.as_uri())

    # Fill text based on template
    if template_path == TEMPLATE_FILE_1:
        # This template uses generic h1 and p
        if page.locator("h1").count() > 0:
            page.locator("h1").evaluate("(element, text) => element.innerText = text", top_green_text) # Reusing top_green_text for h1
        if page.locator(".article-text p").count() > 0: # For template.html
            page.locator(".article-text p").evaluate("(element, text) => element.innerHTML = text", speaker_name) # Reusing speaker_name for body
    elif template_path == TEMPLATE_FILE_SIMPLE:
        # This template uses .body-content
        if page.locator(".body-content").count() > 0:
            page.locator(".body-content").evaluate("(element, text) => element.innerHTML = text", top_green_text) # Reusing top_green_text for body
    elif template_path == TEMPLATE_FILE_4:
        # Image 4 has specific text elements
        if page.locator(".header-title").count() > 0:
            page.locator(".header-title").evaluate("(element, text) => element.innerText = text", top_green_text)
        if page.locator(".main-title .speaker-name").count() > 0:
            page.locator(".main-title .speaker-name").evaluate("(element, text) => element.innerText = text", speaker_name)
        if page.locator(".main-title .sop-title").count() > 0:
            page.locator(".main-title .sop-title").evaluate("(element, text) => element.innerText = text", sop_title)
        if page.locator(".footer-info .follow-text").count() > 0:
            page.locator(".footer-info .follow-text").evaluate("(element, text) => element.innerText = text", follow_text)
        if page.locator(".footer-info .follow-subtext").count() > 0:
            page.locator(".footer-info .follow-subtext").evaluate("(element, text) => element.innerText = text", follow_subtext)

    # Take a screenshot of the main container
    output_path = OUTPUT_DIR / output_filename
    if page.locator(".container").count() > 0: # For template.html and template_image4.html
        page.locator(".container").screenshot(path=str(output_path))
    elif page.locator(".simple-content-container").count() > 0: # For template_simple.html
        page.locator(".simple-content-container").screenshot(path=str(output_path))
    
    print(f"- Generated {output_path.name}")
    page.close()


def main():
    # --- Prepare Output Directory ---
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR)

    # --- Get Input Content from Command Line ---
    if len(sys.argv) != 4: # Expect 3 content arguments + script name
        print("Usage: python main.py \"Content for Image 1 (TITLE|||BODY)\" \"Content for Image 2\" \"Content for Image 3\"")
        sys.exit(1)

    content_1_raw = sys.argv[1]
    content_2 = sys.argv[2]
    content_3 = sys.argv[3]

    # Split content_1_raw into title and body
    if "|||" in content_1_raw:
        title_1, body_1 = content_1_raw.split("|||", 1)
    else:
        title_1 = content_1_raw # Assume it's just the title if no separator
        body_1 = "" # Or handle as error

    with sync_playwright() as p:
        browser = p.chromium.launch()

        # --- Generate Image 1 --- (Using top_green_text for h1, speaker_name for body)
        generate_image(browser, TEMPLATE_FILE_1, title_1, body_1, "", "", "", "image_01.png", VIEWPORT_SIZE_1)

        # --- Generate Image 2 --- (Using top_green_text for body)
        generate_image(browser, TEMPLATE_FILE_SIMPLE, content_2, "", "", "", "", "image_02.png", {'width': 828, 'height': 979})

        # --- Generate Image 3 --- (Using top_green_text for body)
        generate_image(browser, TEMPLATE_FILE_SIMPLE, content_3, "", "", "", "", "image_03.png", {'width': 828, 'height': 806})

        # --- Generate Image 4 --- (REMOVED)
        # generate_image(browser, TEMPLATE_FILE_4, "帮助老板们从1-10打造自运转团队", "大康总 讲", "SOP", "关注我", "一起共同用sop建设高效组织", "image_04.png", VIEWPORT_SIZE_4)

        browser.close()

    print("All images generated successfully.")

    # --- Package Output ---
    archive_name = PROJECT_ROOT / 'xiaohongshu_images'
    shutil.make_archive(str(archive_name), 'zip', OUTPUT_DIR)
    print(f"\nSuccessfully created archive: {archive_name}.zip")

if __name__ == "__main__":
    main()
