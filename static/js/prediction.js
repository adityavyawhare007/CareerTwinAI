const data = JSON.parse(document.getElementById('branch-data').textContent);
const branch = document.getElementById('branch');
function fill(id, values) {
    const select = document.getElementById(id);
    select.replaceChildren();
    if (id === 'career_goal') select.add(new Option('Not decided', ''));
    values.forEach(value => select.add(new Option(value, value)));
}
function updateBranch() {
    const options = data[branch.value];
    fill('favorite_subject', options.subjects);
    fill('interest', options.interests);
    fill('career_goal', options.careers);
    const grid = document.getElementById('technical_skills');
    grid.replaceChildren();
    options.skills.forEach(skill => {
        const label = document.createElement('label');
        const checkbox = document.createElement('input');
        checkbox.type = 'checkbox';
        checkbox.name = 'technical_skills';
        checkbox.value = skill;
        label.append(checkbox, document.createTextNode(skill));
        grid.append(label);
    });
    document.getElementById('other_skills').value = '';
}
branch.addEventListener('change', updateBranch);
updateBranch();
