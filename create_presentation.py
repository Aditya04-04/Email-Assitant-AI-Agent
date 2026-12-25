"""Generate the editable PowerPoint overview for the Email Assistant project."""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


OUTPUT_PATH = Path(__file__).with_name("Email_Assistant_Project_Presentation_Groq.pptx")

GREEN = RGBColor(29, 70, 53)
DEEP_GREEN = RGBColor(20, 48, 37)
MINT = RGBColor(183, 237, 207)
CORAL = RGBColor(225, 122, 93)
PAPER = RGBColor(246, 247, 241)
WHITE = RGBColor(255, 255, 255)
INK = RGBColor(32, 48, 39)
MUTED = RGBColor(99, 114, 105)
PALE_GREEN = RGBColor(231, 240, 233)


def add_text(
    slide,
    text: str,
    x: float,
    y: float,
    width: float,
    height: float,
    *,
    size: int = 18,
    color: RGBColor = INK,
    bold: bool = False,
    font: str = "Aptos",
    align: PP_ALIGN = PP_ALIGN.LEFT,
    vertical: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(width), Inches(height)
    )
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.02)
    frame.margin_right = Inches(0.02)
    frame.margin_top = Inches(0.02)
    frame.margin_bottom = Inches(0.02)
    frame.vertical_anchor = vertical
    for index, line in enumerate(text.split("\n")):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = line
        paragraph.alignment = align
        paragraph.font.name = font
        paragraph.font.size = Pt(size)
        paragraph.font.bold = bold
        paragraph.font.color.rgb = color
        paragraph.space_after = Pt(8 if index < len(text.split("\n")) - 1 else 0)
    return box


def add_rect(slide, x, y, width, height, fill, *, shape=MSO_SHAPE.RECTANGLE):
    item = slide.shapes.add_shape(
        shape, Inches(x), Inches(y), Inches(width), Inches(height)
    )
    item.fill.solid()
    item.fill.fore_color.rgb = fill
    item.line.fill.background()
    return item


def add_base(prs: Presentation, title: str, subtitle: str, number: int):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = PAPER
    add_rect(slide, 0, 0, 13.333, 0.09, CORAL)
    add_text(slide, "EMAIL ASSISTANT  /  PROJECT PRESENTATION", 0.7, 0.38, 7.5, 0.25,
             size=10, color=GREEN, bold=True)
    add_text(slide, title, 0.7, 0.82, 11.9, 0.55, size=30, color=DEEP_GREEN, bold=True)
    add_text(slide, subtitle, 0.72, 1.42, 11.8, 0.45, size=14, color=MUTED)
    add_rect(slide, 0.7, 7.12, 11.95, 0.012, RGBColor(215, 223, 217))
    add_text(slide, "LOCAL EMAIL WORKSPACE  •  MANUAL REVIEW REQUIRED",
             0.72, 7.2, 9.5, 0.17, size=8, color=MUTED, bold=True)
    add_text(slide, f"{number:02d}", 12.05, 7.17, 0.5, 0.22, size=9,
             color=GREEN, bold=True, align=PP_ALIGN.RIGHT)
    return slide


def add_card(slide, x, y, width, height, title, body, *, accent=GREEN, body_size=15):
    card = add_rect(slide, x, y, width, height, WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    card.line.color.rgb = RGBColor(224, 231, 225)
    card.line.width = Pt(0.8)
    add_rect(slide, x, y + 0.12, 0.07, height - 0.24, accent)
    add_text(slide, title, x + 0.25, y + 0.22, width - 0.5, 0.38,
             size=18, color=DEEP_GREEN, bold=True)
    add_text(slide, body, x + 0.25, y + 0.72, width - 0.5, height - 0.88,
             size=body_size, color=MUTED)


def build_presentation() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    prs.core_properties.title = "Email Assistant - Project Presentation"
    prs.core_properties.subject = "A local email summarization and reply drafting project"
    prs.core_properties.author = "Email Assistant Project"

    cover = prs.slides.add_slide(prs.slide_layouts[6])
    cover.background.fill.solid()
    cover.background.fill.fore_color.rgb = DEEP_GREEN
    add_rect(cover, 0, 0, 0.16, 7.5, CORAL)
    add_text(cover, "SOFTWARE PROJECT  /  PRESENTATION", 0.9, 0.8, 6.6, 0.3,
             size=11, color=MINT, bold=True)
    add_text(cover, "Email\nAssistant", 0.9, 1.55, 7.6, 2.0,
             size=45, color=WHITE, bold=True)
    add_text(cover, "A local tool to summarize emails and prepare reply drafts",
             0.95, 3.78, 7.2, 0.7, size=20, color=MINT)
    add_rect(cover, 0.95, 4.76, 1.0, 0.06, CORAL)
    add_text(cover, "Presented by: [Your name]\nClass / section: [Your class]\nDate: [Presentation date]",
             0.95, 5.05, 5.7, 1.25, size=15, color=WHITE)
    add_rect(cover, 9.15, 1.7, 2.55, 3.9, GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(cover, "MAIL\nDESK", 9.42, 2.28, 2.0, 1.0, size=26,
             color=MINT, bold=True, align=PP_ALIGN.CENTER)
    add_rect(cover, 9.6, 3.7, 1.65, 0.09, CORAL)
    add_text(cover, "PASTE  •  PROCESS  •  REVIEW", 8.45, 6.78, 4.0, 0.25,
             size=9, color=MINT, bold=True, align=PP_ALIGN.RIGHT)

    slide = add_base(
        prs, "The problem and the goal",
        "A small productivity project focused on understanding and responding to email text.",
        2,
    )
    add_card(slide, 0.72, 2.12, 5.8, 3.65, "The problem",
             "• Important requests can be buried in long messages.\n"
             "• Writing a clear reply takes time.\n"
             "• A rushed response can miss dates or next steps.",
             accent=CORAL, body_size=17)
    add_card(slide, 6.8, 2.12, 5.8, 3.65, "The project goal",
             "Build a simple workspace where a user can paste an email, request a concise summary or reply draft, then review and edit the result.",
             accent=GREEN, body_size=18)
    add_rect(slide, 0.72, 6.05, 11.88, 0.65, PALE_GREEN,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "Key principle: the assistant prepares text; the user stays in control.",
             1.0, 6.22, 11.3, 0.25, size=16, color=GREEN, bold=True)

    slide = add_base(
        prs, "How a user works with it",
        "The same short workflow supports both summarizing and drafting.",
        3,
    )
    steps = [
        ("01", "Paste", "Add email text or load the sample."),
        ("02", "Choose", "Select summary or reply; choose a tone for replies."),
        ("03", "Generate", "Request a result with one click."),
        ("04", "Review", "Edit the generated text in the result area."),
        ("05", "Use manually", "Copy only after checking it yourself."),
    ]
    x_positions = [0.62, 3.08, 5.54, 8.0, 10.46]
    for index, (number, heading, body) in enumerate(steps):
        x = x_positions[index]
        card = add_rect(slide, x, 2.48, 2.18, 2.7, WHITE,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        card.line.color.rgb = RGBColor(224, 231, 225)
        add_text(slide, number, x + 0.2, 2.7, 0.8, 0.35,
                 size=13, color=CORAL, bold=True)
        add_text(slide, heading, x + 0.2, 3.22, 1.8, 0.42,
                 size=18, color=DEEP_GREEN, bold=True)
        add_text(slide, body, x + 0.2, 3.85, 1.78, 1.1,
                 size=13, color=MUTED)
        if index < len(steps) - 1:
            add_text(slide, "›", x + 2.2, 3.48, 0.25, 0.35,
                     size=24, color=CORAL, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, "The output remains editable and is never sent as an email by the app.",
             0.75, 5.8, 11.8, 0.45, size=17, color=GREEN, bold=True,
             align=PP_ALIGN.CENTER)

    slide = add_base(
        prs, "What the application can do",
        "A focused MVP with input checks, two tasks and a clear boundary between draft and send.",
        4,
    )
    add_card(slide, 0.72, 2.08, 5.8, 1.78, "Summarize",
             "Creates a short overview of the main request, dates and actions in the email.",
             accent=GREEN, body_size=14)
    add_card(slide, 6.8, 2.08, 5.8, 1.78, "Draft a reply",
             "Prepares a concise reply in a selected tone: professional, warm, direct or friendly.",
             accent=CORAL, body_size=14)
    add_card(slide, 0.72, 4.12, 5.8, 1.78, "Input safeguards",
             "Requires email text, validates the requested task and limits input to 15,000 characters.",
             accent=CORAL, body_size=14)
    add_card(slide, 6.8, 4.12, 5.8, 1.78, "Offline demo",
             "Works without a configured key using clearly labeled preview text and reply templates.",
             accent=GREEN, body_size=14)

    slide = add_base(
        prs, "How the pieces fit together",
        "The interface, processing logic and optional AI service each have a separate role.",
        5,
    )
    components = [
        ("Streamlit UI", "Collects text,\nchoice and tone"),
        ("Email logic", "Validates input\nand builds request"),
        ("Result", "Shows editable\nsummary or draft"),
    ]
    positions = [0.82, 5.05, 9.28]
    for index, (heading, body) in enumerate(components):
        x = positions[index]
        card = add_rect(slide, x, 2.42, 3.1, 1.65, WHITE,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        card.line.color.rgb = RGBColor(224, 231, 225)
        add_text(slide, heading, x + 0.2, 2.75, 2.7, 0.36,
                 size=18, color=DEEP_GREEN, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, body, x + 0.2, 3.22, 2.7, 0.65,
                 size=14, color=MUTED, align=PP_ALIGN.CENTER)
        if index < len(components) - 1:
            add_text(slide, "→", x + 3.28, 2.98, 0.65, 0.45,
                     size=25, color=CORAL, bold=True, align=PP_ALIGN.CENTER)
    add_card(slide, 1.35, 4.65, 4.75, 1.35, "AI mode",
             "Uses Groq only when a local key is configured and Generate is clicked.",
             accent=GREEN, body_size=13)
    add_card(slide, 7.22, 4.65, 4.75, 1.35, "Offline mode",
             "Uses local preview logic; email text is not sent to an AI service.",
             accent=CORAL, body_size=13)
    add_text(slide, "Python  •  Streamlit  •  Groq API (optional)  •  python-dotenv",
             1.0, 6.42, 11.3, 0.25, size=12, color=GREEN, bold=True,
             align=PP_ALIGN.CENTER)

    slide = add_base(
        prs, "Tools and technologies",
        "The main technologies used to build, run and present the project.",
        6,
    )
    add_card(slide, 0.72, 2.08, 5.8, 4.35, "Application technologies",
             "• Python — main programming language\n"
             "• Streamlit — interactive browser interface\n"
             "• Groq API — optional AI summaries and replies\n"
             "• OpenAI-compatible Python SDK — connects to Groq's API endpoint\n"
             "• python-dotenv — loads the private key from .env\n"
             "• HTML and CSS — interface styling\n"
             "• Python standard library — text processing and file handling",
             accent=GREEN, body_size=15)
    add_card(slide, 6.8, 2.08, 5.8, 4.35, "Development and presentation tools",
             "• Visual Studio Code — code editor\n"
             "• PowerShell — Windows commands\n"
             "• Python virtual environment, pip and requirements.txt — package setup\n"
             "• unittest — automated tests\n"
             "• python-pptx — generates the editable PowerPoint deck\n"
             "• Web browser — displays the local app",
             accent=CORAL, body_size=15)

    slide = add_base(
        prs, "Privacy, safety and project limits",
        "The app is deliberately a drafting assistant—not an inbox integration or an email sender.",
        7,
    )
    add_card(slide, 0.72, 2.12, 5.8, 3.55, "What it does not do",
             "• Does not connect to Gmail or read an inbox.\n"
             "• Does not send messages or save drafts to an account.\n"
             "• Does not promise every generated detail is correct.\n"
             "• Does not save email text as a project file.",
             accent=CORAL, body_size=16)
    add_card(slide, 6.8, 2.12, 5.8, 3.55, "Responsible use",
             "• Review and edit every result before using it.\n"
             "• Avoid entering sensitive email content in AI mode.\n"
             "• If configured, email text is sent to Groq only after Generate is clicked.\n"
             "• The API key is read from local configuration, not shown in the interface.",
             accent=GREEN, body_size=15)
    add_rect(slide, 0.72, 6.0, 11.88, 0.65, DEEP_GREEN,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "Human review is required. The user makes the final decision.",
             0.95, 6.18, 11.35, 0.24, size=16, color=WHITE, bold=True,
             align=PP_ALIGN.CENTER)

    slide = add_base(
        prs, "Demo plan and conclusion",
        "A short live demonstration can show the complete user journey.",
        8,
    )
    add_card(slide, 0.72, 2.05, 5.8, 3.68, "Run the project",
             "1. Install Python and project requirements.\n"
             "2. Start the app: streamlit run app.py\n"
             "3. Load a sample email.\n"
             "4. Generate a summary, then try a reply draft.\n"
             "5. Review and edit the output.",
             accent=GREEN, body_size=16)
    add_card(slide, 6.8, 2.05, 5.8, 3.68, "What this project demonstrates",
             "• Building a simple interactive Python app.\n"
             "• Separating interface from processing logic.\n"
             "• Handling invalid input and offline use.\n"
             "• Using AI as an optional aid with human review.",
             accent=CORAL, body_size=16)
    add_text(slide, "Thank you", 0.85, 6.12, 4.2, 0.52,
             size=30, color=GREEN, bold=True)
    add_text(slide, "Questions?", 8.0, 6.2, 4.2, 0.4,
             size=21, color=CORAL, bold=True, align=PP_ALIGN.RIGHT)

    prs.save(OUTPUT_PATH)
    print(f"Created {OUTPUT_PATH}")


if __name__ == "__main__":
    build_presentation()
