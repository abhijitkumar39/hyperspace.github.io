#!/usr/bin/env python3
"""Generate an ATS-friendly DOCX resume for Abhijit Kumar."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Abhijit_Kumar_Applied_AI_Engineer.docx"


def set_run_font(run, size=11, bold=False, color=None):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    run.font.size = Pt(size)
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color


def set_paragraph_spacing(paragraph, before=0, after=4, line=1.08):
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line


def add_horizontal_line(paragraph):
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "12")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "222222")
    pBdr.append(bottom)
    pPr.append(pBdr)


def heading(doc, text):
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=12, after=4, line=1.0)
    run = p.add_run(text.upper())
    set_run_font(run, size=12, bold=True, color=RGBColor(0x11, 0x11, 0x11))
    add_horizontal_line(p)
    return p


def body(doc, text, bold=False, size=11, after=4):
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=0, after=after, line=1.08)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    set_paragraph_spacing(p, before=0, after=2, line=1.05)
    # Clear default and add our run for font control
    p.clear()
    run = p.add_run(text)
    set_run_font(run, size=10.5)
    return p


def job_header(doc, company_line, role_line):
    p1 = doc.add_paragraph()
    set_paragraph_spacing(p1, before=8, after=0, line=1.05)
    r1 = p1.add_run(company_line)
    set_run_font(r1, size=11, bold=True)

    p2 = doc.add_paragraph()
    set_paragraph_spacing(p2, before=0, after=3, line=1.05)
    r2 = p2.add_run(role_line)
    set_run_font(r2, size=10.5, bold=False, color=RGBColor(0x33, 0x33, 0x33))


def project_header(doc, title):
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=6, after=2, line=1.05)
    run = p.add_run(title)
    set_run_font(run, size=10.5, bold=True)


def build():
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.55)
        section.bottom_margin = Inches(0.55)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    # Name
    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(name, before=0, after=2, line=1.0)
    r = name.add_run("Abhijit Kumar")
    set_run_font(r, size=20, bold=True)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(title, before=0, after=2, line=1.0)
    r = title.add_run("Applied AI Engineer | LLM Engineer | Backend Engineer")
    set_run_font(r, size=11, bold=True, color=RGBColor(0x22, 0x22, 0x22))

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(contact, before=0, after=2, line=1.05)
    r = contact.add_run(
        "Bengaluru, India  |  +91 7888520230  |  abhijitkumar39@gmail.com"
    )
    set_run_font(r, size=10)

    links = doc.add_paragraph()
    links.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(links, before=0, after=6, line=1.05)
    r = links.add_run(
        "https://abhijitkumar.dev  |  "
        "https://github.com/abhijitkumar39  |  "
        "https://www.linkedin.com/in/abhijit-kumar-79ab26136/"
    )
    set_run_font(r, size=9.5, color=RGBColor(0x22, 0x22, 0x22))

    heading(doc, "Summary")
    body(
        doc,
        "Applied AI and software engineer with 6+ years of experience building production "
        "large language model (LLM) applications, retrieval-augmented generation (RAG) systems, "
        "chatbots, data pipelines, and backend APIs. Delivered tool-augmented conversational AI "
        "for Visa Go at Trantor supporting approximately 30,000 FIFA World Cup 2026 sponsored guests. "
        "Previously led scrape-to-ETL-to-LLM training and RAG pipelines at Way.com, and shipped LLM "
        "inventory optimization with RAG at DecisionPoint. Strong in Python, Scrapy, MongoDB, ETL, "
        "API integrations, chatbot development, and grounding model answers in proprietary data and "
        "live tools. Seeking Applied AI Engineer, LLM Engineer, AI Backend Engineer, Conversational "
        "AI Engineer, or Machine Learning Engineer (Applied) roles.",
        size=10.5,
        after=2,
    )

    heading(doc, "Core Skills")
    skills = [
        (
            "Artificial Intelligence and Machine Learning: ",
            "Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), Chatbots, "
            "Conversational AI, Prompt Engineering, Tool Use, API Grounding, Local Inference, "
            "Ollama, YOLO, Applied NLP",
        ),
        (
            "Data Engineering: ",
            "Python, Scrapy, Web Scraping, ETL Pipelines, Data Cleaning, Data Quality, "
            "Scheduled Jobs, MongoDB, SQLite",
        ),
        (
            "Backend and APIs: ",
            "REST APIs, Backend Development, SerpAPI, Booking.com API, Google Places API, "
            "Weather APIs, Telegram Bot API",
        ),
        (
            "AI Product Delivery: ",
            "Production AI Systems, Enterprise AI, Inventory Optimization, Guest Logistics, "
            "Self-Hosted LLM Deployment, Tailscale",
        ),
    ]
    for label, value in skills:
        p = doc.add_paragraph()
        set_paragraph_spacing(p, before=0, after=3, line=1.05)
        r1 = p.add_run(label)
        set_run_font(r1, size=10.5, bold=True)
        r2 = p.add_run(value)
        set_run_font(r2, size=10.5)

    heading(doc, "Professional Experience")

    job_header(doc, "Trantor | Bengaluru, India", "Backend and Chatbot Engineer, Visa Go Team | 2024 – Present")
    for t in [
        "Build and maintain backend services and production chatbot features for Visa Go, Visa’s invite-only guest application for FIFA World Cup 2026 sponsored guests (approximately 30,000 users).",
        "Develop conversational AI flows that answer match-day logistics questions including venue location, ticket timing, and kickoff-hour guidance.",
        "Integrate live tools and APIs so chatbot responses are grounded in real-time data: SerpAPI for flights, Booking.com for hotels, weather APIs for forecasts, and Google Places for venues and open locations.",
        "Implement guest journey backend support for tickets, schedules, and trip planning from ticket acceptance through day-of navigation.",
        "Ship production artificial intelligence features inside an enterprise AI delivery environment for a high-visibility Visa sponsorship product.",
        "Collaborate on end-to-end guest experience covering Pass, Ask, and Go workflows across backend systems and chatbot interfaces.",
    ]:
        bullet(doc, t)

    job_header(doc, "DecisionPoint", "Software Engineer | August 2023 – 2024")
    for t in [
        "Developed LLM-powered inventory optimization for enterprise mobility across warehouses, stores, and delivery routes.",
        "Implemented retrieval-augmented generation (RAG) so model recommendations cited operational records including stock counts, locations, and recent inventory movement.",
        "Improved data pipelines feeding AI so scans and updates landed as trustworthy rows for retrieval before generation.",
        "Connected warehouse and retail operational data to applied machine learning recommendations usable by floor and logistics teams.",
        "Focused on data quality as a core requirement for reliable LLM and RAG performance in production workflows.",
    ]:
        bullet(doc, t)

    job_header(doc, "Way.com", "Software Engineer, Lead | June 2022 – August 2023")
    for t in [
        "Led scraping, ETL, and AI data preparation for a United States driver application covering parking, car washes, gas, and EV charging.",
        "Built and maintained Scrapy web scrapers on scheduled jobs across fuel, parking, homes, and jobs data sources.",
        "Designed MongoDB landing and ETL pipelines that transformed raw pages into typed prices, hours, coordinates, and listing text.",
        "Prepared cleaned proprietary datasets used to train in-house large language models on company-owned prices, places, and listings.",
        "Implemented RAG so question-time answers retrieved from the proprietary store rather than relying only on generic model knowledge.",
        "Operated continuous Collect, Clean, Train, and RAG pipelines for national brand sources including Shell, Chevron, SpotHero, ParkWhiz, Lennar, Indeed, Glassdoor, LinkedIn, and related sites.",
        "Owned reliability of scheduled collection and cleaning jobs so AI training and retrieval corpora stayed fresh and typed.",
    ]:
        bullet(doc, t)

    job_header(doc, "Awign | Bengaluru, India", "Data Engineer | February 2021 – May 2022")
    for t in [
        "Built and ran ETL pipelines from extract through load for a gig-work platform connecting enterprises and workers across India.",
        "Automated source discovery and data collection so feeds scaled beyond one-off pulls.",
        "Improved data quality, pipeline reliability, and system performance for analytics and operational decision-making.",
        "Partnered with cross-functional teams to gather requirements and deliver matching data engineering solutions.",
    ]:
        bullet(doc, t)

    job_header(doc, "SARCI | Bengaluru, India", "Software Engineer | July 2019 – February 2021")
    for t in [
        "Designed and implemented process automation and ERP improvements for Indian business clients.",
        "Built automated inventory tracking and replenishment planning systems replacing manual inventory workflows.",
        "Worked directly with clients to diagnose ERP gaps and deliver cleaner, easier-to-use automation.",
    ]:
        bullet(doc, t)

    heading(doc, "Projects")

    project_header(doc, "Visa Go Production Chatbot and Guest Backend | Trantor / Visa | 2024 – Present")
    for t in [
        "Production conversational AI with live tool use for flights, hotels, weather, and places.",
        "Backend support for tickets, schedules, and guest logistics at World Cup guest scale.",
        "Portfolio: https://abhijitkumar.dev",
    ]:
        bullet(doc, t)

    project_header(doc, "Proprietary Scrape to Train to RAG Pipeline | Way.com | 2022 – 2023")
    for t in [
        "End-to-end applied AI data flywheel: Scrapy collection, MongoDB storage, ETL cleaning, in-house LLM training, and RAG retrieval.",
        "Multi-domain corpora spanning fuel, parking, homes, and jobs.",
    ]:
        bullet(doc, t)

    project_header(doc, "Inventory LLM and RAG System | DecisionPoint | 2023 – 2024")
    for t in [
        "LLM recommendations for inventory movement grounded by RAG over counts, locations, and movement history.",
    ]:
        bullet(doc, t)

    project_header(doc, "Personal Reminder Assistant | Telegram + Ollama Local LLM | Personal Project")
    for t in [
        "Built a Telegram chatbot backed by a local Ollama model (qwen3:4b) running on a Mac Mini.",
        "Used Tailscale for secure remote access while keeping model inference self-hosted.",
        "Implemented natural language reminder extraction, SQLite persistence, and confirmation replies.",
        "Repository: https://github.com/abhijitkumar39/personal-reminder-assistant",
    ]:
        bullet(doc, t)

    project_header(doc, "Cue | react-gen | Personal Project")
    for t in [
        "Built a Next.js web prototype that turns one sentence and a style into a square reaction image.",
        "Calls Flux through Pollinations, and falls back to a caption graphic if the image call is slow or unavailable.",
        "Repository: https://github.com/abhijitkumar39/react-gen",
    ]:
        bullet(doc, t)

    project_header(doc, "Watchful AI | Personal Project, in progress")
    for t in [
        "Built the webcam path and local YOLO detection that tracks whether a person, a dog, or a cat is visible.",
        "Keeps camera frames on the machine. Natural-language instructions are the next phase and are not built yet.",
        "Repository: https://github.com/abhijitkumar39/watchful-ai",
    ]:
        bullet(doc, t)

    project_header(doc, "AI Portfolio Website | https://abhijitkumar.dev")
    for t in [
        "Product narrative site documenting Visa Go, scrape-to-RAG pipelines, and personal LLM assistant for hiring managers and technical interviewers.",
    ]:
        bullet(doc, t)

    heading(doc, "Education")
    body(doc, "Bachelor of Technology (B.Tech), Computer Science", bold=True, size=11, after=1)
    body(doc, "Punjab Technical University | 2014 – 2019", size=10.5, after=1)
    body(doc, "CGPA: 7.8 / 10.0", size=10.5, after=2)

    heading(doc, "Certifications")
    body(doc, "Claude Certified Developer – Foundations | Anthropic | Issued November 2026", size=10.5, after=1)
    body(doc, "https://www.credly.com/badges/434e0531-d4c6-4ba6-96c7-4f09d31fa7ea/public_url", size=10.5, after=2)

    heading(doc, "Additional Information")
    for t in [
        "Location: Bengaluru, India",
        "Open to Applied AI Engineer, LLM Engineer, AI Software Engineer, Conversational AI Engineer, Machine Learning Engineer (Applied), and AI Backend Engineer roles",
        "Portfolio and case studies: https://abhijitkumar.dev",
        "GitHub: https://github.com/abhijitkumar39",
    ]:
        bullet(doc, t)

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
