import { registerPlugin } from '@capacitor/core';

export interface LanServerStatus {
  running: boolean;
  port: number;
  urls: string[];
}

interface LanServerPluginInterface {
  start(options?: { port?: number }): Promise<LanServerStatus>;
  stop(): Promise<LanServerStatus>;
  status(): Promise<LanServerStatus>;
}

const LanServerNative = registerPlugin<LanServerPluginInterface>('LanServer');

export async function startLanServer(port = 8088): Promise<LanServerStatus> {
  return LanServerNative.start({ port });
}

export async function stopLanServer(): Promise<LanServerStatus> {
  return LanServerNative.stop();
}

export async function getLanServerStatus(): Promise<LanServerStatus> {
  return LanServerNative.status();
}
