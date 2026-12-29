function decodeFloats(encoded) {
  const bytes = Uint8Array.from(atob(encoded), char => char.charCodeAt(0));
  return new Float64Array(bytes.buffer);
}

function makePredictor(model) {
  const vocab = new Map(model.words.map((word, index) => [word, index]));
  const idf = decodeFloats(model.idf);
  const masks = model.masks.map(pattern => new RegExp(pattern, "gi"));
  const heads = model.metrics.map(key => {
    const head = model.heads[key];
    return {...head, weights: head.weights && decodeFloats(head.weights)};
  });
  return function predict(description) {
    let text = description.trim();
    if (!text) throw new Error("Hãy nhập mô tả lỗ hổng bằng tiếng Anh.");
    masks.forEach((mask, i) => {
      text = text.replace(mask, i === 3 ? " CVSS_SCORE_MASK " : " CVSS_VECTOR_MASK ");
    });
    const words = text.toLowerCase().match(/[\p{L}\p{N}_]{2,}/gu) || [];
    const features = new Map();
    function count(term) {
      const id = vocab.get(term);
      if (id !== undefined) features.set(id, (features.get(id) || 0) + 1);
    }
    words.forEach((word, i) => {
      count(word);
      if (i > 0) count(words[i - 1] + " " + word);
    });
    if (!features.size) throw new Error("Mô tả chưa có từ hoặc cụm từ mà mô hình nhận diện. Hãy bổ sung thông tin kỹ thuật bằng tiếng Anh.");
    let norm = 0;
    for (const [id, frequency] of features) {
      const value = frequency * idf[id];
      features.set(id, value);
      norm += value * value;
    }
    norm = Math.sqrt(norm);
    const labels = heads.map(head => {
      if (head.classes.length === 1) return head.classes[0];
      const scores = head.intercepts.map((bias, i) => {
        let sum = 0;
        const offset = i * idf.length;
        for (const [id, value] of features) sum += value / norm * head.weights[offset + id];
        return sum + bias;
      });
      const best = scores.length === 1 ? Number(scores[0] > 0) : scores.indexOf(Math.max(...scores));
      return head.classes[best];
    });
    return {
      labels,
      vector: "CVSS:3.1/" + labels.map((value, i) => model.metrics[i] + ":" + value).join("/"),
      score: model.scores[labels.join("")]
    };
  };
}
