from fastapi import FastAPI, UploadFile, File
from backend.agents.confidence import calculate_confidence
from backend.agents.self_corrector import self_correct
from backend.agents.mitre_mapper import map_to_mitre
from backend.agents.analyzer import analyze_log
from backend.agents.verifier import verify_finding
from backend.agents.reporter import generate_report
from backend.logs.logger import save_log

app = FastAPI(
    title="EvidenceGuard AI"
)


@app.get("/")
def home():

    return {
        "message": "EvidenceGuard AI Running"
    }


@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...)
):

    content = (
        await file.read()
    ).decode(
        "utf-8",
        errors="ignore"
    )

    mitre = map_to_mitre(content)
    confidence = calculate_confidence(content)

    analysis = analyze_log(content)

    save_log(
        "analysis",
        analysis
    )

    verification = verify_finding(
        analysis
    )

    analysis = self_correct(
        analysis,
        verification
    )

    save_log(
        "verification",
        verification
    )

    report = generate_report(
        analysis,
        verification
    )

    return {
    "analysis": analysis,
    "verification": verification,
    "confidence_score": confidence,
    "mitre_mapping": mitre,
    "report": report
}