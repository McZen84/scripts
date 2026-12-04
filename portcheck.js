#!/usr/bin/env node
// Small helper: report which of a list of TCP ports accept a connection on a host.
import net from "node:net";

const DEFAULT_PORTS = [22, 80, 443, 3000, 5432, 8080];

function check(host, port, timeout = 1500) {
  return new Promise((resolve) => {
    const s = new net.Socket();
    let done = false;
    const finish = (open) => {
      if (done) return;
      done = true;
      s.destroy();
      resolve({ port, open });
    };
    s.setTimeout(timeout);
    s.once("connect", () => finish(true));
    s.once("timeout", () => finish(false));
    s.once("error", () => finish(false));
    s.connect(port, host);
  });
}

async function main() {
  const host = process.argv[2] || "127.0.0.1";
  const ports = process.argv.slice(3).map(Number).filter(Boolean);
  const list = ports.length ? ports : DEFAULT_PORTS;
  const results = await Promise.all(list.map((p) => check(host, p)));
  for (const r of results) {
    console.log(`${host}:${r.port} ${r.open ? "open" : "closed"}`);
  }
}

main();
