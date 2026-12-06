const root = document.getElementById("assistant");

const branch = document.getElementById("branch");
const category = document.getElementById("category");
const search = document.getElementById("search");
const list = document.getElementById("question-list");
const count = document.getElementById("question-count");
const answer = document.getElementById("answer");
const selected = document.getElementById("selected-question");
const customSection = document.getElementById("custom-section");
const customInput = document.getElementById("custom-question");
const askButton = document.getElementById("ask-button");
const copyButton = document.getElementById("copy-button");

let categories = [];
let customId = null;
let activeId = null;
let branchVersion = 0;
let answerVersion = 0;

function resetAnswer() {

    answerVersion++;
    selected.textContent = "";
    answer.textContent = "Select a question to view its answer.";
    copyButton.hidden = true;
    customSection.hidden = true;
    askButton.disabled = false;
    customInput.value = "";
    activeId = null;
}

function showMessage(message) {

    list.replaceChildren();

    const p = document.createElement("p");

    p.className = "placeholder";
    p.textContent = message;

    list.appendChild(p);
}

branch.addEventListener("change", async () => {

    const version = ++branchVersion;

    resetAnswer();

    categories = [];
    customId = null;

    category.replaceChildren(
        new Option("Select Question Category", "")
    );

    category.disabled = true;
    search.disabled = true;
    search.value = "";
    count.textContent = "";

    if (!branch.value) {

        showMessage("Select your engineering branch.");

        return;
    }

    showMessage("Loading questions...");

    try {

        const response = await fetch(
            root.dataset.questionsUrl
            + "?branch="
            + encodeURIComponent(branch.value)
        );

        const data = await response.json();

        if (version !== branchVersion) return;

        if (!response.ok) {

            throw new Error(data.error || "Unable to load questions.");
        }

        categories = data.categories;

        categories.forEach((group, index) => {

            category.add(
                new Option(group.category, String(index))
            );

            group.questions.forEach(q => {

                if (q.custom) customId = q.id;
            });
        });

        category.disabled = false;
        search.disabled = false;

        category.value = "0";

        renderQuestions();

    } catch (error) {

        if (version === branchVersion) {
            showMessage(error.message);
        }
    }
});

function createQuestionButton(q) {

    const button = document.createElement("button");

    button.className = "question-button";
    button.textContent = q.question;

    if (q.id === activeId) {
        button.classList.add("active");
    }

    if (q.custom) {
        button.classList.add("custom-button");
    }

    button.addEventListener("click", () => {

        activeId = q.id;

        if (q.custom) {

            answerVersion++;

            customSection.hidden = false;
            copyButton.hidden = true;
            askButton.disabled = false;

            selected.textContent = "Other Question / Query";

            answer.textContent =
                "Enter your own question and select Get Answer.";

            customInput.focus();

        } else {

            customSection.hidden = true;

            requestAnswer(q.id, q.question);
        }

        renderQuestions();
    });

    return button;
}

function renderQuestions() {

    list.replaceChildren();

    const term = search.value.toLowerCase().trim();

    const group = categories[Number(category.value)];

    let questions = [];

    if (term) {

        questions = categories.flatMap(
            group => group.questions
        ).filter(q =>
            !q.custom &&
            q.question.toLowerCase().includes(term)
        );

    } else if (category.value !== "" && group) {

        questions = group.questions.filter(q => !q.custom);
    }

    count.textContent =
        questions.length + " predefined questions available";

    questions.forEach(q => {

        list.appendChild(createQuestionButton(q));
    });

    if (!questions.length && term) {

        showMessage("No matching questions found.");
    }

    if (customId) {

        list.appendChild(createQuestionButton({
            id: customId,
            question: "Other Question / Query",
            custom: true
        }));
    }
}

category.addEventListener("change", () => {

    search.value = "";

    resetAnswer();

    renderQuestions();
});

search.addEventListener("input", renderQuestions);

async function requestAnswer(id, question, custom = "") {

    const version = ++answerVersion;

    selected.textContent = question;
    answer.textContent = "Generating answer...";
    copyButton.hidden = true;
    askButton.disabled = true;

    try {

        const response = await fetch(
            root.dataset.answerUrl,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    branch: branch.value,
                    question_id: id,
                    custom_question: custom,
                    csrf_token: root.dataset.csrf
                })
            }
        );

        const data = await response.json();

        if (version !== answerVersion) return;

        if (!response.ok) {

            throw new Error(
                data.error || "Unable to generate answer."
            );
        }

        answer.textContent = data.answer;
        copyButton.hidden = false;

    } catch (error) {

        if (version === answerVersion) {
            answer.textContent = error.message;
        }

    } finally {

        if (version === answerVersion) {
            askButton.disabled = false;
        }
    }
}

askButton.addEventListener("click", () => {

    const question = customInput.value.trim();

    if (!question) {

        answer.textContent = "Please enter your question.";

        return;
    }

    requestAnswer(customId, question, question);
});

copyButton.addEventListener("click", async () => {

    try {

        await navigator.clipboard.writeText(
            answer.textContent
        );

        copyButton.textContent = "Copied!";

        setTimeout(() => {

            copyButton.textContent = "Copy Answer";

        }, 1500);

    } catch {

        copyButton.textContent = "Copy manually";
    }
});