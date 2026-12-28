import { fetchPulls, PullRequest } from "./api";

export function render(repo: string): void {
    fetchPulls(repo).then((pulls: PullRequest[]) => {
        const list = document.getElementById("pulls")
        if (list) {
            list.replaceChildren(...pulls.map((pull) => {
                const item = document.createElement("li")
                item.textContent = `${pull.title} (${pull.suggestions.join(", ")})`
                return item
            }))
        }
    }).catch((error: unknown) => {
        console.error(error)
        const list = document.getElementById("pulls")
        if (list) {
            const item = document.createElement("li")
            item.textContent = "The pull requests could not be loaded. Reload the page to try again."
            list.replaceChildren(item)
        }
    })
}

const repo = new URLSearchParams(window.location.search).get("repo");
if (repo) {
    render(repo);
}
