const $ = (id) => document.getElementById(id);

let currentPath = [];

async function api(url, options = {}) {
    const response = await fetch(url, {
        credentials: "same-origin",
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {})
        },
        ...options
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Something went wrong.");
    }

    return data;
}

function showMessage(id, message) {
    $(id).textContent = message;
}

async function loadSubjects() {
    try {
        const data = await api("/api/subjects");

        ["goal", "subject-change"].forEach((id) => {
            const select = $(id);
            select.innerHTML = "";

            const placeholder = document.createElement("option");
            placeholder.value = "";
            placeholder.textContent = "Select a subject";
            select.appendChild(placeholder);

            data.subjects.forEach((subject) => {
                const option = document.createElement("option");
                option.value = subject;
                option.textContent = subject;
                select.appendChild(option);
            });
        });
    } catch (error) {
        showMessage("login-message", error.message);
    }
}

function showDashboard(data) {
    $("login-section").hidden = true;
    $("dashboard").hidden = false;

    $("student-name").textContent = data.name;
    $("subject-change").value = data.goal;

    currentPath = data.path || [];
    renderPath();
    loadKnowledgeGraph();
    loadQuizHistory();
}

function renderPath() {
    const container = $("learning-path");
    container.innerHTML = "";

    if (!currentPath.length) {
        container.textContent = "No learning concepts available.";
        return;
    }

    currentPath.forEach((item, index) => {
        const card = document.createElement("div");
        card.className = "concept";

        // Topic heading
        const heading = document.createElement("h3");
        heading.textContent = (index + 1) + ". " + item.name;

        // Status
        const status = document.createElement("span");
        status.className = "status " + item.status;
        status.textContent = item.status.toUpperCase();

        // Quiz score
        const description = document.createElement("p");
        const score = item.score == null ? null : Number(item.score);

        description.textContent =
            "Score: " + (score === null ? "Not attempted" : score + "%");

        // Progress bar
        const progressContainer = document.createElement("div");
        progressContainer.className = "score-progress";

        const progressBar = document.createElement("div");
       progressBar.className = "score-progress-bar";

        const percentage = score === null
            ? 0
            : Math.max(0, Math.min(100, score));

        progressBar.style.width = percentage + "%";

        if (score === null) {
            progressBar.style.backgroundColor = "#9ca3af";
        } else if (percentage < 40) {
            progressBar.style.backgroundColor = "#ef4444";
        } else if (percentage < 60) {
            progressBar.style.backgroundColor = "#f97316";
        } else if (percentage < 70) {
            progressBar.style.backgroundColor = "#eab308";
        } else if (percentage < 90) {
            progressBar.style.backgroundColor = "#22c55e";
        } else {
            progressBar.style.backgroundColor = "#3b82f6";
        }

        progressContainer.appendChild(progressBar);

        card.append(heading, status, description, progressContainer);

        // Notes
        if (item.notes) {
            const notes = document.createElement("a");
            notes.href = item.notes;
            notes.textContent = "Notes";
            notes.target = "_blank";
            notes.rel = "noopener noreferrer";
            notes.style.marginRight = "15px";
            card.appendChild(notes);
        }

        // Videos
        if (item.video) {
            const video = document.createElement("a");
            video.href = item.video;
            video.textContent = "Videos";
            video.target = "_blank";
            video.rel = "noopener noreferrer";
            card.appendChild(video);
        }

        // Practice task
        if (item.task) {
            const task = document.createElement("p");
            task.textContent = "Practice: " + item.task;
            card.appendChild(task);
        }

        // Quiz button
        if (item.status !== "locked") {
            const button = document.createElement("button");
            button.textContent = "Take Quiz";
            button.addEventListener("click", () => loadQuiz(item));
            card.appendChild(button);
        }

        container.appendChild(card);
    });
}

async function loadQuiz(item) {
    try {
        const questions = await api("/api/quiz/" + encodeURIComponent(item.id));

        $("quiz-panel").hidden = false;
        $("quiz-title").textContent = "Quiz: " + item.name;
        $("quiz-message").textContent = "";

        const form = $("quiz-form");
        form.innerHTML = "";

        questions.forEach((question, index) => {
            const box = document.createElement("div");
            box.className = "question";

            const heading = document.createElement("h3");
            heading.textContent = (index + 1) + ". " + question.q;
            box.appendChild(heading);

            question.options.forEach((option, optionIndex) => {
                const label = document.createElement("label");

                const input = document.createElement("input");
                input.type = "radio";
                input.name = "question-" + index;
                input.value = optionIndex;
                input.required = true;

                label.append(input, document.createTextNode(option));
                box.appendChild(label);
            });

            form.appendChild(box);
        });

        const submit = document.createElement("button");
        submit.type = "submit";
        submit.textContent = "Submit Quiz";
        form.appendChild(submit);

        $("quiz-panel").scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

        form.onsubmit = async (event) => {
            event.preventDefault();

            const answers = questions.map((_, index) => {
                const selected = form.querySelector(
                    'input[name="question-' + index + '"]:checked'
                );

                return selected ? Number(selected.value) : -1;
            });

            try {
                submit.disabled = true;

                const data = await api(
                    "/api/quiz/" + encodeURIComponent(item.id),
                    {
                        method: "POST",
                        body: JSON.stringify({ answers })
                    }
                );

                $("quiz-panel").hidden = true;
                showDashboard(data);

                showMessage(
                    "login-message",
                    "Quiz submitted successfully! Your learning path is updated."
                );

            } catch (error) {
                showMessage("quiz-message", error.message);
                submit.disabled = false;
            }
        };

    } catch (error) {
        alert(error.message);
    }
}

$("login-form").addEventListener("submit", async (event) => {
    event.preventDefault();

    showMessage("login-message", "Connecting...");

    const payload = {
        name: $("name").value.trim(),
        email: $("email").value.trim(),
        password: $("password").value,
        goal: $("goal").value
    };

    try {
        const data = await api("/api/login", {
            method: "POST",
            body: JSON.stringify(payload)
        });

        showMessage("login-message", "");
        showDashboard(data);

    } catch (error) {
        showMessage("login-message", error.message);
    }
});

$("change-subject").addEventListener("click", async () => {
    try {
        const data = await api("/api/subject", {
            method: "POST",
            body: JSON.stringify({
                goal: $("subject-change").value
            })
        });

        $("quiz-panel").hidden = true;
        showDashboard(data);

    } catch (error) {
        alert(error.message);
    }
});

$("logout").addEventListener("click", () => {
    location.reload();
});

async function loadKnowledgeGraph() {
    console.log("Knowledge graph function started");
    const container = $("knowledge-graph");
    if (!container) return;

    container.textContent = "Loading knowledge graph...";

    try {
        const data = await api("/api/graph");
        console.log("Graph API response:", data);

        if (!data.nodes || data.nodes.length === 0) {
            container.textContent = "No concepts available.";
            return;
        }

        const NS = "http://www.w3.org/2000/svg";
        const nodeWidth = 170;
        const nodeHeight = 85;
        const gapX = 100;
        const gapY = 65;

        const colors = {
            ready: "#d1fae5",
            mastered: "#dbeafe",
            revise: "#fef3c7",
            locked: "#e5e7eb"
        };

        const borders = {
            ready: "#059669",
            mastered: "#2563eb",
            revise: "#d97706",
            locked: "#6b7280"
        };

        const nodes = data.nodes;
        const levels = {};
        const visiting = new Set();

        function getLevel(id) {
            if (levels[id] !== undefined) return levels[id];
            if (visiting.has(id)) return 0;

            visiting.add(id);

            const prerequisites = data.edges
                .filter(edge => edge.to === id)
                .map(edge => edge.from);

            let level = 0;

            prerequisites.forEach(pre => {
                level = Math.max(level, getLevel(pre) + 1);
            });

            visiting.delete(id);
            levels[id] = level;
            return level;
        }

        nodes.forEach(node => getLevel(node.id));

        const columns = {};

        nodes.forEach(node => {
            const level = levels[node.id];
            if (!columns[level]) columns[level] = [];
            columns[level].push(node);
        });

        const maxLevel = Math.max(...Object.keys(columns).map(Number));

        const maxRows = Math.max(
            ...Object.values(columns).map(column => column.length)
        );

        const width = (maxLevel + 1) * (nodeWidth + gapX) + 80;
        const height = maxRows * (nodeHeight + gapY) + 80;

        const positions = {};

        Object.entries(columns).forEach(([level, column]) => {
            column.forEach((node, index) => {
                positions[node.id] = {
                    x: 40 + Number(level) * (nodeWidth + gapX),
                    y: 40 + index * (nodeHeight + gapY)
                };
            });
        });

        const svg = document.createElementNS(NS, "svg");

        svg.setAttribute("viewBox", `0 0 ${width} ${height}`);
        svg.setAttribute("class", "knowledge-graph-svg");
        svg.setAttribute("role", "img");
        svg.setAttribute("aria-label", "Learning knowledge graph");

        function element(tag, attributes) {
            const item = document.createElementNS(NS, tag);

            Object.entries(attributes).forEach(([key, value]) => {
                item.setAttribute(key, value);
            });

            return item;
        }

        const defs = element("defs", {});

        const marker = element("marker", {
            id: "graph-arrow",
            markerWidth: "10",
            markerHeight: "10",
            refX: "8",
            refY: "3",
            orient: "auto"
        });

        marker.appendChild(element("path", {
            d: "M0,0 L0,6 L9,3 z",
            fill: "#64748b"
        }));

        defs.appendChild(marker);
        svg.appendChild(defs);

        data.edges.forEach(edge => {
            const from = positions[edge.from];
            const to = positions[edge.to];

            if (!from || !to) return;

            svg.appendChild(element("line", {
                x1: from.x + nodeWidth,
                y1: from.y + nodeHeight / 2,
                x2: to.x - 5,
                y2: to.y + nodeHeight / 2,
                stroke: "#64748b",
                "stroke-width": "3",
                "marker-end": "url(#graph-arrow)"
            }));
        });

        nodes.forEach(node => {
            const pos = positions[node.id];
            const status = node.status || "locked";
            const group = element("g", {});

            group.appendChild(element("rect", {
                x: pos.x,
                y: pos.y,
                width: nodeWidth,
                height: nodeHeight,
                rx: "12",
                fill: colors[status] || colors.locked,
                stroke: borders[status] || borders.locked,
                "stroke-width": "2.5"
            }));

            const label = element("text", {
                x: pos.x + nodeWidth / 2,
                y: pos.y + 30,
                "text-anchor": "middle",
                "font-size": "13",
                "font-weight": "600",
                fill: "#1f2937"
            });

            const words = node.name.split(" ");
            let line = "";
            let lineNumber = 0;

            words.forEach(word => {
                if ((line + " " + word).trim().length > 19) {
                    const span = element("tspan", {
                        x: pos.x + nodeWidth / 2,
                        dy: lineNumber === 0 ? "0" : "17"
                    });

                    span.textContent = line;
                    label.appendChild(span);
                    line = word;
                    lineNumber++;
                } else {
                    line = (line + " " + word).trim();
                }
            });

            if (line) {
                const span = element("tspan", {
                    x: pos.x + nodeWidth / 2,
                    dy: lineNumber === 0 ? "0" : "17"
                });

                span.textContent = line;
                label.appendChild(span);
            }

            group.appendChild(label);

            const statusText = element("text", {
                x: pos.x + nodeWidth / 2,
                y: pos.y + 68,
                "text-anchor": "middle",
                "font-size": "12",
                fill: "#374151"
            });

            statusText.textContent =
                status.charAt(0).toUpperCase() + status.slice(1);

            group.appendChild(statusText);
            svg.appendChild(group);
        });

        container.replaceChildren(svg);

} catch (error) {
    console.error("Knowledge graph error:", error);

    container.textContent =
        "Could not load knowledge graph: " + error.message;
}
}
async function loadQuizHistory() {
    const container = $("quiz-history");
    const totalAttempts = $("total-attempts");
    const averageScore = $("average-score");
    const highestScore = $("highest-score");

    if (!container || !totalAttempts || !averageScore || !highestScore) {
        console.error("Quiz analytics HTML elements are missing.");
        return;
    }

    try {
        const data = await api("/api/quiz-history");

        totalAttempts.textContent = data.analytics.total_attempts;
        averageScore.textContent = data.analytics.average_score + "%";
        highestScore.textContent = data.analytics.highest_score + "%";

        container.innerHTML = "";

        if (!data.history.length) {
            container.textContent = "No quiz attempts yet.";
            return;
        }

        data.history.forEach(item => {
            const entry = document.createElement("div");
            entry.className = "history-entry";

            const topic = document.createElement("strong");
            topic.textContent = item.concept;

            const score = document.createElement("span");
            score.textContent = item.score + "%";

            const date = document.createElement("p");
            date.textContent = new Date(item.date).toLocaleString();

            entry.append(topic, score, date);
            container.appendChild(entry);
        });

    } catch (error) {
        console.error("Quiz history error:", error);
        container.textContent = "Unable to load quiz history.";
    }
}