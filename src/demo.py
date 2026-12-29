"""Synthetic documents generated in memory; no personal data."""
import pymupdf as fitz

DEMO = {
    "Factory quality handbook.pdf": (
        "Quality inspection. Measure nozzle diameter with a calibrated gauge. Record each defective part and quarantine the batch when the tolerance is exceeded.",
        "Corrective action. Apply a root cause analysis using five whys. Check the manufacturing process, verify corrective action and update the inspection plan.",
    ),
    "IT security guide.pdf": (
        "Account security. Use multifactor authentication, unique passwords and least privilege. Report suspicious emails to the security team.",
        "Incident response. Isolate affected systems, preserve audit logs and inform the incident response team. Restore only from verified backups.",
    ),
    "Warehouse operations.pdf": (
        "Inventory management. Reorder material when the stock falls below the minimum threshold. Cycle counting improves stock accuracy.",
        "Shipping. Check the delivery address, packaging and documentation. Record the shipment tracking number before dispatch.",
    ),
}


def demo_pdfs():
    for name, pages in DEMO.items():
        with fitz.open() as pdf:
            for body in pages:
                page = pdf.new_page()
                page.insert_textbox(fitz.Rect(55, 55, 540, 770), body, fontsize=12)
            yield name, pdf.tobytes(no_new_id=True)
