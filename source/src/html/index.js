/**
 * Returns interpolated html as-is.
 * Leverages lit-html VS Code plugin for authoring html in js.
 */
export const html = (strings, ...values) =>
  String.raw({ raw: strings }, ...values);

/**
 * Returns interpolated html with option for post-processor binding.
 * Leverages lit-html VS Code plugin for authoring html in js.
 */
export function Html(strings, ...values) {
  const result = html(strings, ...values);
  return this ? this(result) : result;
}
