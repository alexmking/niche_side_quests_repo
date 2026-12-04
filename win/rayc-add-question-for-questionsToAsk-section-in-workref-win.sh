# !/bin/bash

# Required parameters:
# @raycast.schemaVersion 1
# @raycast.title Add Question to QUESTIONS-TO-ASK Section of WorkRef
# @raycast.mode silent
# @raycast.argument1 { "type": "text", "placeholder": "question" }
# @raycast.description Add a question to the QUESTIONS-TO-ASK section of ssot-workref.txt
# @raycast.packageName Developer Utils
# @raycast.icon ➕


# MISC ICONS I MAY WANT TO USE WITH THIS DOWN THE ROAD: 📌🎯🔎📍⭐👀✨🧙‍♂️🪄"


# Documentation:
# @raycast.author alexmking921
# @raycast.authorURL https://raycast.com/alexmking921




############ MY BRIEF EXPL OF THIS SCRIPT ############
#### This script adds questions to the **QUESTIONS-TO-ASK section** of Ref/WorkRef.txt files.
#### Give it the question; it calls "add_question_to_workref_questions_section.py", which fills the first empty
#### Q:/A:/----- entry, or appends a new 3-line entry (+ blank line) if none are left.





# FILE="$HOME/ssot-refs.txt"
# /usr/local/bin/alexScripts/raycast_scripts/ssot-refs.txt
# FILE="/usr/local/bin/alexScripts/raycast_scripts/ssot-refs.txt"
# FILE="/Users/alexking/local_docs/GIT_STUFF/niche_side_quests_repo/_universal/keyboard-shortcuts.html"
# FILE="/Users/alexking/local_docs/GIT_STUFF/niche_side_quests_repo/mac/.zshrc"
# FILE="D:\git\niche_side_quests_repo\_universal\ssot-refs.md"
# FILE="D:\git\niche_side_quests_repo\win\ALL_PATHS.txt"
# FILE="D:\git\niche_side_quests_repo\win\workRef-ssot.txt"
FILE="D:\git\niche_side_quests_repo\win\ssot-workref.txt"


QUESTION="$1"
python_script="D:\git\niche_side_quests_repo\win\scr-add_question_to_workref_questions_section.py"

if [ -n "$QUESTION" ]; then
    python "$python_script" "$QUESTION"
else
    echo "Error: A question must be provided."
    exit 1
fi





