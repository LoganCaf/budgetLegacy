(() => {
  const apiBaseUrl =
    document.body?.dataset?.plaidApiBaseUrl?.replace(/\/+$/, "") ||
    "http://localhost:8080";

  const api = (path) => `${apiBaseUrl}${path}`;

  const renderJson = (payload) => {
    const pre = document.getElementById("response");
    if (!pre) return;
    pre.textContent = JSON.stringify(payload, null, 2);
  };

  const fetchJson = async (url, options) => {
    const res = await fetch(url, options);
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data?.error_message || `Request failed: ${res.status}`);
    return data;
  };

  const getStatus = async () => fetchJson(api("/api/info"), { method: "GET" });

  const getTransactions = async () => fetchJson(api("/api/transactions"), { method: "GET" });

  const createLinkToken = async () => {
    const data = await fetchJson(api("/api/create_link_token"), { method: "POST" });
    if (!data.link_token) throw new Error("Missing link_token from Plaid API");
    return data.link_token;
  };

  const linkAccountButton = document.getElementById("link-account");
  if (!linkAccountButton || typeof Plaid === "undefined") return;

  const init = async () => {
    try {
      const status = await getStatus();
      if (status?.connected) {
        renderJson(await getTransactions());
        return;
      }

      const handler = Plaid.create({
        token: await createLinkToken(),
        onSuccess: async (publicToken) => {
          await fetchJson(api("/api/set_access_token"), {
            method: "POST",
            body: JSON.stringify({ public_token: publicToken }),
            headers: { "Content-Type": "application/json" },
          });
          renderJson(await getTransactions());
        },
      });

      linkAccountButton.addEventListener("click", () => handler.open());
    } catch (err) {
      renderJson({ error: String(err?.message || err) });
    }
  };

  init();
})();
