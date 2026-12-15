import cohere

co = cohere.ClientV2()

transcription = co.audio.transcriptions.create(
    model="cohere-transcribe-2.0",
    language="auto",
    file=open("./sample.wav", "rb"),
)

print(transcription)
