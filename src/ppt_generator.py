from pptx import Presentation
import os


class PPTGenerator:

    def generate(self, summary):

        prs = Presentation()

        # -----------------------------
        # Slide 1
        # -----------------------------
        slide = prs.slides.add_slide(prs.slide_layouts[0])

        slide.shapes.title.text = "Monthly Portfolio Health Review"

        slide.placeholders[1].text = summary["executive_summary"]

        # -----------------------------
        # Slide 2
        # -----------------------------
        slide = prs.slides.add_slide(prs.slide_layouts[1])

        slide.shapes.title.text = "Portfolio Trends"

        body = slide.placeholders[1].text_frame

        for trend in summary["trends"]:
            body.add_paragraph().text = trend

        # -----------------------------
        # Slide 3
        # -----------------------------
        slide = prs.slides.add_slide(prs.slide_layouts[1])

        slide.shapes.title.text = "Emerging Risks"

        body = slide.placeholders[1].text_frame

        for risk in summary["emerging_risks"]:
            body.add_paragraph().text = risk

        # -----------------------------
        # Slide 4
        # -----------------------------
        slide = prs.slides.add_slide(prs.slide_layouts[1])

        slide.shapes.title.text = "Recommendations"

        body = slide.placeholders[1].text_frame

        for rec in summary["recommendations"]:
            body.add_paragraph().text = rec

        # -----------------------------
        # Save
        # -----------------------------
        os.makedirs("../outputs/presentation", exist_ok=True)

        prs.save("../outputs/presentation/Monthly_Report.pptx")

        print("PowerPoint Generated Successfully!")