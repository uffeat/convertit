/**
 * Returns interpolated html as-is.
 * Leverages lit-html VS Code plugin for authoring html in js/ts.
 */
export const html = (
  strings: TemplateStringsArray,
  ...values: unknown[]
): string => String.raw({ raw: strings }, ...values);

/**
 * Returns interpolated html with option for post-processor binding.
 * Leverages lit-html VS Code plugin for authoring html in js/ts.
 */
export function Html(
  this: ((result: string) => unknown) | undefined,
  strings: TemplateStringsArray,
  ...values: unknown[]
) {
  const result = html(strings, ...values);
  return this ? this(result) : result;
}
