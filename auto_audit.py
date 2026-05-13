import subprocess
import datetime
from pathlib import Path
from anthropic import Anthropic

client = Anthropic()

MODEL = "claude-sonnet-4-6"

TARGET = "192.168.10.0/24"

SYSTEM_PROMPT = """
You are a cybersecurity audit assistant.

Analyze lab scan results and provide:
- Risk summary
- Open ports identified
- Potential security concerns
- Segmentation observations
- Recommendations

Do not invent findings.
Only analyze provided evidence.
"""
def run_nmap():
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"scan_{timestamp}.txt"

    cmd = [
        "nmap",
        "-sV",
        "-O",
        TARGET,
        "-oN",
        output_file
    ]

    print(f"\nRunning scan against {TARGET}...\n")

    result = subprocess.run(cmd)

    if result.returncode != 0:
        print("Nmap scan failed.")
        exit()

    return output_file

def analyze_scan(scan_file):
    text = Path(scan_file).read_text()

    response = client.messages.create(
        model=MODEL,
        max_tokens=1500,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"""
Analyze this internal lab scan.

Provide:
1. Executive Summary
2. Hosts Found
3. Open Ports
4. Risks
5. Recommendations
6. Final Security Posture

Scan Results:
{text}
"""
            }
        ]
    )

    return response.content[0].text

def save_report(report):
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"audit_report_{timestamp}.txt"

    Path(report_file).write_text(report)

    return report_file

def main():
    print("=== Automated Cybersecurity Audit Tool ===")

    scan_file = run_nmap()

    print(f"\nScan saved to: {scan_file}")

    print("\nAnalyzing results with Claude...\n")

    report = analyze_scan(scan_file)

    report_file = save_report(report)

    print(report)

    print(f"\nAudit report saved to: {report_file}")

if __name__ == "__main__":
    main()
