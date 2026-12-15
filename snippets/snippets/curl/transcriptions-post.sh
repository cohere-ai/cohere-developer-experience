curl --request POST \
  --url https://api.cohere.com/v2/audio/transcriptions \
  --header "Authorization: Bearer $CO_API_KEY" \
  --form model=cohere-transcribe-2.0 \
  --form language=auto \
  --form file=@./sample.wav
