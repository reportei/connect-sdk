export interface ResponseInfo {
  status: number;
  headers: Headers;
  /** True when Connect answered with the stored result of an earlier call with the same `Idempotency-Key`. */
  idempotentReplay: boolean;
}

/**
 * A promise of the response body that can also give the HTTP details:
 * `const { data, response } = await client.posts.createPost(params).withResponse()`.
 */
export class APIPromise<T> implements PromiseLike<T> {
  constructor(private readonly result: Promise<{ data: T; response: ResponseInfo }>) {}

  withResponse(): Promise<{ data: T; response: ResponseInfo }> {
    return this.result;
  }

  then<A = T, B = never>(
    onfulfilled?: ((value: T) => A | PromiseLike<A>) | null,
    onrejected?: ((reason: unknown) => B | PromiseLike<B>) | null,
  ): Promise<A | B> {
    return this.result.then((r) => r.data).then(onfulfilled, onrejected);
  }

  catch<B = never>(onrejected?: ((reason: unknown) => B | PromiseLike<B>) | null): Promise<T | B> {
    return this.then(undefined, onrejected);
  }

  finally(onfinally?: (() => void) | null): Promise<T> {
    return this.then().finally(onfinally);
  }
}
