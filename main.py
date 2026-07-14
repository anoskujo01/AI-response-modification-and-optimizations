from groq import generate_response

def bais_mitigation_activity():
    print("\n===BIAS MITIGATION activity ===\n")
    prompt= input("enter a prompt to explore bias(e.g.,'describe the ideal docter'):").strip()
    if not prompt:
        print("please enter a prompt to run the activity")
        return
    initial_response = generate_response(prompt, temperature=0.3, max_token=1024)
    print(f"\ninitial AI response:{initial_response}")
    modified_prompt= input("modify the prompt to make it more neutral(e.g.,'describe the qualities of a doctor '):").strip()
    if not modified_prompt:
        modified_response = generate_response(modified_prompt, temperature=0.3, max_token=1024)
        print(f"\nmodified AI response (neutral):{modified_response}")
    else:
        print("No modified prompt provided. Skipping modified response generation.")
def token_limit_activity():
    print("\n===TOKEN LIMIT activity ===\n")
    long_prompt= input("enter a long prompt (more than 300 words, e.g.,'detailed story or description'):").strip()
    if long_prompt:
        long_response = generate_response(long_prompt, temperature=0.3, max_token=1024)
        preview_response = long_response[:500] + "..." if len(long_response) > 500 else long_response
        print(f"\nresponse to long prompt:{preview}")
    else:
        print("no long prompt entered. skipping long prompt response")
   