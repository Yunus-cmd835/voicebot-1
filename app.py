import gradio as gr
from gtts import gTTS

# Predefined answers
predefined_answers = {
    "What should we know about your life story in a few sentences?":
        "I’m Yunus Evangeline from Chittoor, India. I’ve always been fascinated by AI and software development. I started learning programming from scratch, built real projects, and focused on creating solutions that are practical, scalable, and user-friendly. I’m persistent, curious, and always looking to challenge myself.",
    
    "What’s your #1 superpower?":
        "My superpower is problem-solving under pressure. I can quickly understand complex challenges, break them down, and deliver working solutions efficiently.",
    
    "What are the top 3 areas you’d like to grow in?":
        "I’d like to grow in advanced AI model deployment, cloud architecture, and full-stack development best practices.",
    
    "What misconception do your coworkers have about you?":
        "Some people think I’m reserved, but I’m actually highly collaborative and always ready to share ideas and help others.",
    
    "How do you push your boundaries and limits?":
        "I take on tasks that are outside my comfort zone, learn new skills quickly, and iterate until I achieve results. I treat every challenge as an opportunity to improve."
}

def voicebot(user_input):
    # Fetch predefined answer if exists, else fallback
    answer = predefined_answers.get(user_input, 
        "I’m happy to answer, but this question is not in my predefined set. Please ask one of the main interview questions."
    )
    
    # Generate speech
    try:
        tts = gTTS(text=answer, lang='en')
        audio_file = "reply.mp3"
        tts.save(audio_file)
        return answer, audio_file
    except Exception as e:
        return answer + f" (Audio failed: {str(e)})", None

# Example questions
examples = [[q] for q in predefined_answers.keys()]

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🗣️ Yunus Voicebot
        A zero-setup, offline interview-style voicebot.
        💬 Ask any of the predefined interview questions.
        🔊 Includes voice playback via gTTS.
        """
    )

    user_input = gr.Textbox(label="Your Question", placeholder="Ask an interview question...")
    output_text = gr.Textbox(label="Yunus Voicebot’s Reply")
    output_audio = gr.Audio(label="Voice Output", type="filepath")
    submit = gr.Button("🎙️ Talk to Yunus Bot")

    submit.click(fn=voicebot, inputs=user_input, outputs=[output_text, output_audio])
    gr.Examples(examples=examples, inputs=user_input)

demo.launch(share=True)

