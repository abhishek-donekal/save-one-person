// Some older database entries were imported with doubled apostrophes ("didn''t").
// Show them as a normal apostrophe. Only touches '' between two letters.
export function cleanText(text: string): string {
  return text.replace(/([\p{L}\p{N}])''(?=\p{L})/gu, "$1'")
}

/** Same fix for every text field of a database row. */
export function cleanRow<T extends object>(row: T): T {
  return Object.fromEntries(
    Object.entries(row).map(([k, v]) => [k, typeof v === 'string' && !/url|slug|^id$/.test(k) ? cleanText(v) : v]),
  ) as T
}
