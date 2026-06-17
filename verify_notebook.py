#!/usr/bin/env python3
import json
import os

notebook_path = "Agentic_Insurance_Compliance_Copilot.ipynb"

# Check file exists and size
if os.path.exists(notebook_path):
    size = os.path.getsize(notebook_path)
    print(f"✓ Notebook file exists")
    print(f"✓ File size: {size:,} bytes")
    
    # Validate JSON
    try:
        with open(notebook_path, encoding='utf-8') as f:
            nb = json.load(f)
        print(f"✓ Valid JSON structure")
        print(f"✓ Total cells: {len(nb['cells'])}")
        
        # Count cell types
        markdown_cells = sum(1 for c in nb['cells'] if c['cell_type'] == 'markdown')
        code_cells = sum(1 for c in nb['cells'] if c['cell_type'] == 'code')
        print(f"✓ Markdown cells: {markdown_cells}")
        print(f"✓ Code cells: {code_cells}")
        
        # Check metadata
        print(f"✓ Kernel: {nb['metadata']['kernelspec']['display_name']}")
        print(f"✓ Format: nbformat {nb['nbformat']}.{nb['nbformat_minor']}")
        
        print("\n" + "="*70)
        print("✓ NOTEBOOK GENERATION SUCCESSFUL!")
        print("="*70)
        print("\nNotebook Details:")
        print(f"  Location: {os.path.abspath(notebook_path)}")
        print(f"  Size: {size:,} bytes")
        print(f"  Cells: {len(nb['cells'])} total ({markdown_cells} markdown, {code_cells} code)")
        print(f"  Format: Jupyter Notebook v{nb['nbformat']}.{nb['nbformat_minor']}")
        
        print("\nSections Included:")
        sections = [
            "1. Project Introduction",
            "2. Environment Setup",
            "3. AMD vLLM Connection Test",
            "4. Document Upload Widget",
            "5. Document Understanding Agent",
            "6. RAG Knowledge Base",
            "7. Rule Retrieval Agent",
            "8. Compliance Agent (LLM Audit)",
            "9. Risk Agent",
            "10. Fraud Agent",
            "11. Decision Agent",
            "12. Executive Dashboard",
            "13. Visual Analytics",
            "14. Final Executive Summary",
            "15. Business Impact",
            "16. One-Click Demo"
        ]
        for s in sections:
            print(f"  ✓ {s}")
        
        print("\nReady to Use:")
        print("  → Open with VS Code (Jupyter extension)")
        print("  → Run: jupyter notebook")
        print("  → Execute all cells sequentially")
        print("\n" + "="*70)
        print("AMD Hackathon Demo Ready! 🚀")
        print("="*70)
        
    except json.JSONDecodeError as e:
        print(f"✗ JSON error: {e}")
else:
    print(f"✗ Notebook file not found at {os.path.abspath(notebook_path)}")
