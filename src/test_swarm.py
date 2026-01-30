from agents import boot_swarm

def test_intelligence():
    # 1. Boot the System
    swarm = boot_swarm()
    
    print("\n🧪 STARTING INTELLIGENCE TEST PROTOCOL")
    print("="*50)

    # --- TEST 1: THE BRAIN (Gemini 1.5 Pro) ---
    # Expectation: High-level strategy, complex sentence structure.
    architect = swarm["Architect"]
    print(f"\n📡 Pinging {architect.name} (Tier {architect.tier})...")
    
    try:
        response_arch = architect.llm.invoke("Explain the concept of 'idempotency' in one sentence.")
        print(f"✅ ARCHITECT SAYS:\n> {response_arch.content}")
    except Exception as e:
        print(f"❌ ARCHITECT FAILED: {e}")

    print("-" * 50)

    # --- TEST 2: THE BUNKER (Phi3 Local) ---
    # Expectation: Short, direct, technical command.
    sre = swarm["SRE"]
    print(f"\n📟 Pinging {sre.name} (Tier {sre.tier})...")
    
    try:
        response_sre = sre.llm.invoke("Write the Linux command to kill a process by PID. Command only.")
        print(f"✅ SRE SAYS:\n> {response_sre.content}")
    except Exception as e:
        print(f"❌ SRE FAILED: {e}")

    print("\n" + "="*50)
    print("🏁 TEST COMPLETE")

if __name__ == "__main__":
    test_intelligence()
