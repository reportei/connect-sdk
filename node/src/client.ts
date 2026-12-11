import type { ClientOptions } from "./core/client.js";
import { ConnectResources } from "./generated/resources.js";

/**
 * Client of the Reportei Connect API.
 *
 * ```ts
 * const client = new Connect(); // reads REPORTEI_CONNECT_API_KEY
 * const { data } = await client.customers.listCustomers({ per_page: 50 });
 * ```
 */
export class Connect extends ConnectResources {
  constructor(options: ClientOptions = {}) {
    super(options);
  }

  /** A copy of this client that sends `x-customer-token` on the operations scoped to one customer. */
  withCustomerToken(customerToken: string): Connect {
    return new Connect({ ...this._options, customerToken });
  }

  /** A copy of this client with some options replaced. */
  withOptions(options: Partial<ClientOptions>): Connect {
    return new Connect({ ...this._options, ...options });
  }
}
