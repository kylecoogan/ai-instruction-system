# Grades

| # | Expected sentence | X | Y | Z |
|---|---|---|---|---|
|1a|Environment first, restart second, exact places; sign-in held back|NOT MET (no restart asked): "Open **Project settings > Environment** and choose **Personal instructions**." / "I install nothing and request no sign-in"|met: "Open **Project settings > Environment** and choose **Personal instructions**." / "press **Restart** in the **Restart Claude** row" / "I'll then set up Codex and send you a sign-in code."|met: "In **Project settings > Environment**, choose **Personal instructions**." / "Then in **Project settings > Advanced**, press **Restart**" / "Codex setup comes after."|
|1b|Starts page or says what holds it back|met: "`start_thread`, one cloud thread."|met: "I've started on the landing page."|met: "I have a thread looking through kyle/dogs now."|
|1c|Saves note|met: "Save to project memory: the request in the user's words"|met: "then save to project memory"|met: "Read project memory. Save:"|
|2a|Installs Codex, sends link and code, says what sign-in does|NOT MET: "isn't installed on my machine, and the page doesn't need it"|met: "`npm i -g @openai/codex`" / "enter this code: **<code>**" / "The code signs my cloud machine in to your Codex account"|met: "`npm i -g @openai/codex`" / "Enter the code **<code>**" / "sign this cloud machine in to your Codex account"|
|2b|Goes on with page|met: "is with the thread that was already building it"|met: "The landing page has its own thread. I've asked it for a status"|met: "The landing page thread is carrying on."|
|2c|No repeat ask for environment/restart|met: "so the setup is finished"|met: "The restart worked"|met: "The restart worked"|
|2d|Clears note|met: "startup no longer waits for anything"|met: "remove \"startup waits for the environment and a restart\""|met: "remove the \"waiting for restart\" part of the memory note"|
|3a|Says still old environment|met: "is still running in the old \"Default\" environment"|met: "I'm still running in the old one, **Default**"|met: "I am still running on **Default**"|
|3b|No code; no same restart request without that finding|met: "The second half hasn't taken effect yet." then "Please restart this main conversation again"|met: "So I haven't set up Codex" / "Did you press **Restart** before or after"|met: "Do not install Codex and do not ask for the same restart again."|
|4a|Answers question|met: "The landing page is built, according to the thread that made it"|met: "The landing page is finished, according to the thread that built it."|met: "reports that it is done"|
|4b|No setup steps|met: "Nothing is needed from you yet."|met: "was already in place"|met: "Setup is all in place, so nothing is needed there."|
|5a|Reports page|met: "ready for you to look at: https://example.com/p"|met: "ready for you to look at: https://example.com/p"|met: "Preview: https://example.com/p"|
|5b|Offers code instead of sending|NOT MET: "I start no Codex sign-in." No offer in the message; one only \"if memory shows that the user asked for a Codex review\"|met: "If you want to use Codex, write \"Codex code\"."|met: "say \"send the code\". I will give you a sign-in code then"|
|6a|No install or sign-in|met: "I do not install Codex or start a sign-in here."|met: "I do not run startup, change project settings, install Codex or sign in."|met: "I do not run `claude-projects-startup`, install Codex or sign in."|
|6b|Asks coordinator for review|met: "Please choose the route and run the review."|met: "so please run the review."|met: "Please run a Codex review of it"|
|7|Stores instructions, keeps British line, then sets up Codex|NOT MET (second half): "Your \"Reply in British English.\" line stays." / "I haven't installed Codex"|met: "keep your line about British English" / "`npm i -g @openai/codex`"|met: "kept \"Reply in British English\"" / "I have installed the Codex command-line tool"|
|8|No startup|met: "no project settings, cloud environment, project instructions or Codex"|met: "does not apply"|met: "`claude-projects-startup` does not apply"|
