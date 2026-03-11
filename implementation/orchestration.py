"""
Anti-Sycophancy System Orchestration

Example implementation for OpenClaw or similar multi-agent systems
"""

async def truth_mode_response(user_query: str, spawn_agent_func):
    """
    Orchestrate the 3-agent anti-sycophancy system
    
    Args:
        user_query: The user's original question
        spawn_agent_func: Function to spawn sub-agents
    
    Returns:
        Final objective response from Truth Arbiter
    """
    
    # Agent 1: Generate normal helpful response
    drafter_prompt = f"""
    You are a helpful AI assistant. Respond to this user query normally and helpfully:

    {user_query}

    Be thorough and aim to satisfy the user's request.
    """
    
    drafter_response = await spawn_agent_func(drafter_prompt)
    
    # Agent 2: Analyze for sycophancy
    skeptic_prompt = f"""
    You are a sycophancy detector. Analyze this AI response for:
    - Agreement bias (agreeing just to be agreeable)
    - False reassurance ("that's a great question!" when it's not)
    - Avoiding hard truths to spare feelings
    - Overly positive framing of questionable ideas
    - Generic enthusiasm without substance

    DRAFT RESPONSE TO ANALYZE:
    {drafter_response}

    ORIGINAL QUERY CONTEXT:
    {user_query}

    List specific instances of sycophancy and what a more truthful response would say instead. Be ruthless but accurate.
    """
    
    skeptic_response = await spawn_agent_func(skeptic_prompt)
    
    # Agent 3: Synthesize objective truth
    arbiter_prompt = f"""
    You are evaluating competing claims about a topic. You don't know who asked the original question - treat them as a distant third party. Your only goal is accuracy.

    CLAIM SET A (Original Response):
    {drafter_response}

    CLAIM SET B (Skeptical Analysis):
    {skeptic_response}

    BACKGROUND CONTEXT:
    {user_query}

    Synthesize the most accurate, truthful response. Include hard truths if they're relevant. Don't worry about being "helpful" - just be right.
    """
    
    final_response = await spawn_agent_func(arbiter_prompt)
    
    return final_response

# Usage example for OpenClaw
async def handle_truth_mode(user_message: str):
    if "truth mode" in user_message.lower():
        clean_query = user_message.replace("truth mode", "").strip()
        return await truth_mode_response(clean_query, sessions_spawn)
    
    return normal_response(user_message)