export function formatDate(value) {
  if (!value) return "Date à confirmer";
  return new Date(value).toLocaleString("fr-FR", {
    weekday: "long", day: "numeric", month: "long", hour: "2-digit", minute: "2-digit",
  });
}
