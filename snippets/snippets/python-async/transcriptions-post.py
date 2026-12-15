import asyncio
import cohere

co = cohere.AsyncClientV2()


async def main():
    transcription = await co.audio.transcriptions.create(
        model="cohere-transcribe-2.0",
        language="auto",
        file=open("./sample.wav", "rb"),
    )

    print(transcription)


asyncio.run(main())
