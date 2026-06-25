async function addNote() {
    const input = document.getElementById("noteInput");
    const text = input.value;
    const response = await fetch("/notes", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text
        })
    });
    const data = await response.json();
    alert(data.message);
    loadNotes()
}
async function loadNotes(){
    const response = await fetch("/notes");
    const data = await response.json();
    const list = document.getElementById("notesList");
    list.innerHTML = "";
    data.notes.forEach(function(note) {
        const li = document.createElement("li");
        li.textContent = note[1];
        const editButton = document.createElement("button");
        editButton.textContent = "Изменить";
        editButton.onclick = function() {
            editNote(note[0]);
        };
        li.appendChild(editButton);
        const button = document.createElement("button");
        button.textContent = "Удалить";
        button.onclick = function() {
            deleteNote(note[0]);
        };
        li.appendChild(button);
        list.appendChild(li);
    });
}
loadNotes();
async function deleteNote(id){
    await fetch("/notes/" + id, {
        method: "DELETE"
    });
    loadNotes();
}
async function editNote(id) {
    const newText = prompt("Введите новый текст заметки:");
    if (newText) {
        await fetch("/notes/" + id, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: newText
            })
        });
        loadNotes();
    }
}