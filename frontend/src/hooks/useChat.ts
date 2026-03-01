import { useCallback, useState } from "react";
import { createChatSession, sendChatMessage } from "../api/client";
import type { ChatMessageItem } from "../api/types";

export function useChat() {
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<ChatMessageItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [plan, setPlan] = useState<Record<string, unknown> | null>(null);

  const startSession = useCallback(async () => {
    const session = await createChatSession();
    setSessionId(session.session_id);
    setMessages([]);
    setPlan(null);
    return session.session_id;
  }, []);

  const sendMessage = useCallback(
    async (text: string) => {
      let sid = sessionId;
      if (!sid) {
        sid = await startSession();
      }

      setMessages((prev) => [...prev, { role: "user", content: text }]);
      setLoading(true);

      try {
        const response = await sendChatMessage(sid!, text);
        setMessages((prev) => [
          ...prev,
          { role: "assistant", content: response.response, plan: response.plan },
        ]);
        if (response.plan) {
          setPlan(response.plan);
        }
      } catch (err) {
        setMessages((prev) => [
          ...prev,
          { role: "assistant", content: "Sorry, an error occurred. Please try again." },
        ]);
      } finally {
        setLoading(false);
      }
    },
    [sessionId, startSession]
  );

  return { messages, loading, sendMessage, plan, sessionId, startSession };
}
