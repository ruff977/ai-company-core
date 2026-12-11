import json
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).parent
AGENTS_DIR = ROOT / "agents"
PROJECTS_DIR = ROOT / "projects"

AGENTS = {
    "architect": "Software Architect",
    "developer": "Software Developer",
    "qa-engineer": "QA Engineer",
    "security-engineer": "Security Engineer",
    "cfo": "Financial Officer",
    "marketing": "Marketing Officer"
}

def show_agents():
    print("\n=== AI COMPANY TEAM ===")
    for filename, title in AGENTS.items():
        path = AGENTS_DIR / f"{filename}.md"
        status = "READY" if path.exists() else "NOT FOUND"
        print(f"{title}: {status}")

def create_project():
    idea = input("\nDescribe your project: ").strip()
    if not idea:
        print("Project description cannot be empty.")
        return

    project_id = datetime.now().strftime("project_%Y%m%d_%H%M%S")
    project_dir = PROJECTS_DIR / project_id
    project_dir.mkdir(parents=True, exist_ok=True)

    tasks = [
        {"agent": "Software Architect", "task": "Design project architecture"},
        {"agent": "Marketing Officer", "task": "Research target customers"},
        {"agent": "Financial Officer", "task": "Estimate project costs"},
        {"agent": "Software Developer", "task": "Plan implementation"},
        {"agent": "Security Engineer", "task": "Review security requirements"},
        {"agent": "QA Engineer", "task": "Prepare testing plan"}
    ]

    report = {
        "project_id": project_id,
        "idea": idea,
        "status": "PLANNED",
        "tasks": tasks
    }

    (project_dir / "plan.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"\nProject created: {project_id}")
    print(f"Tasks created: {len(tasks)}")
    print(f"Plan saved in: {project_dir / 'plan.json'}")

def main():
    print("================================")
    print("     AI SOFTWARE COMPANY")
    print("        ENGINE v0.1")
    print("================================")
    show_agents()

    while True:
        print("\n1. Create a project")
        print("2. View team")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            create_project()
        elif choice == "2":
            show_agents()
        elif choice == "3":
            print("AI COMPANY ENGINE closed.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
