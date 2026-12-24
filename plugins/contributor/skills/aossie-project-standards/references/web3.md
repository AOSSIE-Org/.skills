# Smart contracts and their frontends: SC-01 to SC-04, DAPP-01 to DAPP-04

Rules for writing contracts are in the `aossie-architecture` skill (`web3-standards.md`).

## Contracts

- **Tests:** use Foundry or Hardhat. Cover edge cases, access control and every revert. Use fuzz and
  invariant tests for anything that moves or counts funds.
- **Deployments (SC-01, SC-02):** deploy with a script in the repo, first to a testnet, and verify the
  source on the block explorer. Record every deployment, including tests, in `Deployments.md`:

  | Date | Network (chain ID) | Contract | Version / commit | Address (explorer link) | Constructor arguments | Status |
  |------|--------------------|----------|------------------|-------------------------|-----------------------|--------|
  | | | | | | | test, active or deprecated |

- **Final version (SC-03, SC-04):** peers audit the exact commit that will be deployed (see
  `aossie-peer-audit`), after `security-review` and Slither. Any later change needs another look.
  Deploying to a mainnet costs money and cannot be undone: people decide and sign, never an agent.
- Never handle private keys or seed phrases. Use a hardware wallet or an encrypted keystore, not a
  key in `.env`.

## Frontends

The requirements in [web.md](web.md) apply too.

- **No SaaS (DAPP-01):** no WalletConnect, Reown, hosted wallet kits, Infura or Alchemy keys, or
  hosted indexers that the app needs in order to work. Discover browser wallets through EIP-6963,
  and use viem or ethers directly. Some wallet libraries include WalletConnect by default: check
  the dependency tree. Offer several public RPC endpoints and let users enter their own. Read
  history from events or the user's node.
- **Terms of Use (DAPP-02, DAPP-03):** a page linked from the footer, and a modal on the first visit
  that must be accepted before using the app. Store the acceptance locally with the version of the
  terms, and ask again when they change. You may draft the text; the contributor has the mentors
  approve it.
- **Interaction (DAPP-04):** take addresses per chain from configuration that matches
  `Deployments.md`. Handle the wrong network, a rejected signature, pending and failed transactions.
  Show what the user is about to sign. Test the whole flow on a testnet.
