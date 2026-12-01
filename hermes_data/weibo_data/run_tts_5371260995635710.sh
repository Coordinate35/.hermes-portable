#!/usr/bin/env bash
set -eu
TEXT="$(cat /home/coordinate35/hermes_data/weibo_data/voice_text_5371260995635710.txt)"
WIN_TTS_MAX_TIME=300 bash /home/coordinate35/.hermes/scripts/win_tts.sh "$TEXT" /tmp/weibo_voice.wav
