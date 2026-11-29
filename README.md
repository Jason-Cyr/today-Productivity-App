# Build your own Today

I asked AI to help me keep up. It gave me a daily brief. Now I had one more thing to read.

So I built Today. When I get half an hour between meetings, I can open it and see which priority needs attention, what I promised someone, and what can wait. Give this kit to your coding agent to build a version around your day.

**Watch on YouTube:** [How a Busy Executive Uses Codex to Manage Their Work](https://www.youtube.com/watch?v=Pjv3B4kGvjI)

## Start with one sentence

Open Codex, Claude Code, Cursor, or another coding agent that can fetch a public repository, write local files and run commands. Paste this:

> Build my own private Today app from https://github.com/Jason-Cyr/today-Productivity-App. Set it up, run it, and open it for me.

Your agent handles the download, setup, coding and testing. You can start without a GitHub account or a connected inbox.

## What happens next?

1. **See it working.** Your agent builds a local dashboard using a fictional day. Open a meeting to see what to prepare, or open a follow-up to see the message behind it.
2. **Make it yours.** Tell the agent what you’re trying to move forward. Today keeps up to five priorities in view. You can start with one.
3. **Connect a source when you’re ready.** Choose email and calendar independently. You might use Gmail with Google Calendar, Outlook mail with an iCloud calendar, or an entirely different combination. Your agent checks which read-only connections are available, wires up the providers you choose, and asks for sign-in when needed. Providers need an accessible connector, API, or compatible reader. Chat and meeting notes are optional. You can also keep using sample data or enter items yourself.

Once it’s running, try asking **“What can I move forward before my next meeting?”** or **“Who am I waiting on?”** At the end of the week, ask **“Which of my priorities actually got time on my calendar?”**

Today also keeps day notes, prepares an editable weekly status, and shows what its background jobs actually checked. If a meeting recap mentions a promise without naming the owner, Today creates a follow-up to verify who owns it. You can ask for more detail right on that action.

Your agent follows the [complete rebuild brief](REBUILD-BRIEF.md), based on the original system. It builds and tests the local application, then connects the sources you authorize. The public kit contains fictional data. Your agent builds your personal version in a separate local workspace. The [agent instructions](AGENTS.md), [tool access guide](TOOLS.md) and [eight background jobs](agents/README.md) are here if you’re curious about the details.

You’re welcome to use, adapt and share the kit under the [MIT License](LICENSE).
