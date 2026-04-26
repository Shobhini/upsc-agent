// frontend/src/components/ChatInterface.jsx
import { useState, useRef, useEffect } from "react"
import { Button } from "@/components/ui/button"
import { Textarea } from "@/components/ui/textarea"
import { ScrollArea } from "@/components/ui/scroll-area"
import ReactMarkdown from "react-markdown"

const API_URL = "http://localhost:8000"

export default function ChatInterface() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState("")
  const [loading, setLoading] = useState(false)
  const bottomRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  async function sendMessage() {
    if (!input.trim() || loading) return

    const userMessage = { role: "user", content: input }
    const history = messages.map((m) => ({ role: m.role, content: m.content }))

    setMessages((prev) => [...prev, userMessage, { role: "assistant", content: "" }])
    setInput("")
    setLoading(true)

    try {
      const res = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: input, history }),
      })

      if (!res.ok) {
        throw new Error(`Server error: ${res.status}`)
      }

      const reader = res.body.getReader()
      const decoder = new TextDecoder()

      while (true) {
        const { done, value } = await reader.read()
        if (done) break
        const chunk = decoder.decode(value)
        setMessages((prev) => {
          const updated = [...prev]
          updated[updated.length - 1] = {
            ...updated[updated.length - 1],
            content: updated[updated.length - 1].content + chunk,
          }
          return updated
        })
      }
    } catch (err) {
      setMessages((prev) => {
        const updated = [...prev]
        updated[updated.length - 1] = {
          ...updated[updated.length - 1],
          content: `[Error] Could not connect to the server. Please check if the backend is running. (${err.message})`,
        }
        return updated
      })
    } finally {
      setLoading(false)
    }
  }

  function handleKeyDown(e) {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (
    <div className="flex flex-col h-screen bg-background">
      {/* Header */}
      <div className="bg-orange-600 text-white px-6 py-4 shrink-0">
        <h1 className="text-xl font-bold">UPSC AI Prep Agent</h1>
        <p className="text-orange-100 text-sm">Ask about syllabus, PYQs, current affairs, or answer writing</p>
      </div>

      {/* Messages */}
      <ScrollArea className="flex-1 px-4 py-6">
        {messages.length === 0 && (
          <div className="text-center text-muted-foreground mt-20">
            <p className="text-lg">Start by asking about any UPSC topic</p>
            <p className="text-sm mt-2">
              e.g. &quot;Explain cooperative federalism&quot; or &quot;Show PYQs on environment&quot;
            </p>
          </div>
        )}
        <div className="space-y-4">
          {messages.map((msg, i) => (
            <div key={i} className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}>
              <div
                className={`max-w-3xl px-4 py-3 rounded-lg whitespace-pre-wrap text-sm ${
                  msg.role === "user"
                    ? "bg-orange-600 text-white"
                    : "bg-card border border-border text-card-foreground shadow-sm"
                }`}
              >
                {msg.role === "assistant" ? (
                  <ReactMarkdown className="prose prose-sm max-w-none">
                    {msg.content || (loading && i === messages.length - 1 ? "▌" : "")}
                  </ReactMarkdown>
                ) : (
                  msg.content
                )}
              </div>
            </div>
          ))}
          <div ref={bottomRef} />
        </div>
      </ScrollArea>

      {/* Input */}
      <div className="border-t bg-card px-4 py-4 shrink-0">
        <div className="flex gap-3 max-w-4xl mx-auto">
          <Textarea
            className="flex-1 resize-none focus-visible:ring-orange-500"
            rows={2}
            placeholder="Ask about any UPSC topic..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            disabled={loading}
          />
          <Button
            onClick={sendMessage}
            disabled={loading || !input.trim()}
            className="bg-orange-600 hover:bg-orange-700 text-white self-end"
          >
            {loading ? "..." : "Send"}
          </Button>
        </div>
        <p className="text-xs text-muted-foreground text-center mt-2">Enter to send · Shift+Enter for new line</p>
      </div>
    </div>
  )
}
