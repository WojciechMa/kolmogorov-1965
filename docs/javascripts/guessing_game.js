// Guessing game for docs/implementation/guessing-game.md. Rounds come from guessing_game_rounds.js.
(function () {
  function el(tag, text, cls) {
    const e = document.createElement(tag);
    if (text !== undefined) e.textContent = text;
    if (cls) e.className = cls;
    return e;
  }

  function start(root, rounds) {
    let i = 0, you = 0, model = 0;

    function showRound() {
      const r = rounds[i];
      root.replaceChildren();
      root.append(el("p", `Round ${i + 1} of ${rounds.length}`, "gg-progress"));
      const ru = el("p", "", "gg-context");
      ru.append(document.createTextNode(r.context + " "), el("strong", "…"));
      root.append(ru, el("p", r.english, "gg-english"));
      const buttons = el("div", undefined, "gg-options");
      r.options.forEach(o => {
        const b = el("button", `${o.word} (${o.gloss})`, "md-button");
        b.addEventListener("click", () => answer(r, o, buttons));
        buttons.append(b);
      });
      root.append(buttons);
    }

    function answer(r, picked, buttons) {
      buttons.querySelectorAll("button").forEach(b => (b.disabled = true));
      const right = picked.word === r.answer;
      you += right;
      model += r.free_guess.word === r.answer;
      const real = r.options.find(o => o.word === r.answer);
      root.append(el("p", right ? "Right." : `Not this time. Tolstoy wrote «${r.answer}» (${real.gloss}).`, "gg-verdict"));
      const full = el("p", "", "gg-context");
      full.append(document.createTextNode(r.context + " "), el("strong", r.answer), document.createTextNode(r.rest));
      root.append(full);

      const table = el("table");
      const head = el("tr");
      ["Option", "Model probability", ""].forEach(t => head.append(el("th", t)));
      table.append(head);
      [...r.options].sort((a, b) => b.p - a.p).forEach(o => {
        const row = el("tr");
        const notes = [];
        if (o.word === r.answer) notes.push("real word");
        if (o.word === r.model_pick) notes.push("model's best option");
        row.append(el("td", `${o.word} (${o.gloss})`), el("td", `${(100 * o.p).toFixed(2)} %`), el("td", notes.join(", ")));
        table.append(row);
      });
      root.append(el("p", `The model only sees the previous word, «${r.previous}». Its probabilities for the four options:`), table);
      const fg = r.free_guess;
      const free = r.answer_rank === 1
        ? `Without the list, the model's own guess over all ${r.vocab_size.toLocaleString("en")} words it knows is «${fg.word}» (${fg.gloss}, ${(100 * fg.p).toFixed(2)} %): the real word.`
        : `Without the list, the model's own guess over all ${r.vocab_size.toLocaleString("en")} words it knows is «${fg.word}» (${fg.gloss}, ${(100 * fg.p).toFixed(2)} %). The real word is number ${r.answer_rank.toLocaleString("en")} on its list.`;
      root.append(el("p", free));

      const next = el("button", i + 1 < rounds.length ? "Next round" : "See the score", "md-button md-button--primary");
      next.addEventListener("click", () => { i += 1; i < rounds.length ? showRound() : showScore(); });
      root.append(next);
    }

    function showScore() {
      root.replaceChildren();
      const table = el("table");
      const head = el("tr");
      ["Guesser", "Right", "Knows"].forEach(t => head.append(el("th", t)));
      table.append(head);
      [["You", you, "whatever you know about language, people and stories"],
       ["Bigram model (volumes 1–3), own guess without the list", model, "one previous word"],
       ["Chance, on average", rounds.length / 4, "nothing"]].forEach(([who, n, knows]) => {
        const row = el("tr");
        row.append(el("td", who), el("td", `${n} of ${rounds.length}`), el("td", knows));
        table.append(row);
      });
      root.append(table);
      const again = el("button", "Play again", "md-button");
      again.addEventListener("click", () => { i = 0; you = 0; model = 0; showRound(); });
      root.append(again);
    }

    showRound();
  }

  function init() {
    const root = document.getElementById("guessing-game");
    if (root && window.GUESSING_GAME) start(root, window.GUESSING_GAME);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
