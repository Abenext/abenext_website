/* Abenext website. Vanilla JS, progressive enhancement: the page works fully without it. */
(function () {
	"use strict";
	var doc = document, root = doc.documentElement;
	var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
	var canAnimate = "IntersectionObserver" in window && !reduce.matches;

	function $(s, c) { return (c || doc).querySelector(s); }
	function $$(s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); }

	/* Sticky header shadow */
	var header = $(".abx-header");
	function onScroll() { if (header) header.classList.toggle("is-scrolled", window.scrollY > 8); }
	window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

	/* Reveal on scroll: starts before content enters the viewport, and never leaves a section empty */
	if (canAnimate) {
		root.classList.add("abx-motion-ready");
		var groups = new Map();
		var pending = $$("[data-reveal]");
		pending.forEach(function (el) {
			var g = el.parentElement, k = groups.get(g) || 0;
			el.style.setProperty("--i", Math.min(k, 4)); groups.set(g, k + 1);
			el.setAttribute("data-reveal", "pending");
		});
		function show(el) { if (el.getAttribute("data-reveal") === "pending") el.setAttribute("data-reveal", "visible"); }
		var io = new IntersectionObserver(function (entries) {
			entries.forEach(function (e) { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } });
		}, { rootMargin: "0px 0px 20% 0px", threshold: 0 });
		pending.forEach(function (el) { io.observe(el); });
		/* Safety net for fast scrolling and anchor jumps: anything above the fold line is shown at once */
		var sweepQueued = false;
		function sweep() {
			sweepQueued = false;
			var limit = window.innerHeight * 1.2;
			pending = pending.filter(function (el) {
				if (el.getAttribute("data-reveal") !== "pending") return false;
				if (el.getBoundingClientRect().top < limit) { show(el); io.unobserve(el); return false; }
				return true;
			});
		}
		window.addEventListener("scroll", function () { if (!sweepQueued) { sweepQueued = true; requestAnimationFrame(sweep); } }, { passive: true });
		window.addEventListener("hashchange", sweep);
		window.addEventListener("load", sweep);
		setTimeout(sweep, 50);
	}

	/* Next Path: draw the stroke when it enters view */
	function drawPaths() {
		$$(".abx-path path").forEach(function (p) {
			if (!canAnimate || !p.getTotalLength) return;
			/* Strokes don't scale with the SVG, so on wide screens the dash must cover the drawn length */
			var m = p.getScreenCTM(), len = p.getTotalLength() * (m ? Math.max(1, m.a, m.d) : 1);
			p.style.strokeDasharray = len; p.style.strokeDashoffset = len;
			var obs = new IntersectionObserver(function (en) {
				if (!en[0].isIntersecting) return; obs.disconnect();
				var draw = p.animate([{ strokeDashoffset: len }, { strokeDashoffset: 0 }],
					{ duration: 1400, easing: "cubic-bezier(0.16,1,0.3,1)", fill: "forwards", delay: +(p.dataset.delay || 0) });
				/* Drawn: drop the dash so the line stays whole when the window is resized */
				draw.onfinish = function () { p.style.strokeDasharray = p.style.strokeDashoffset = ""; draw.cancel(); };
			}, { threshold: 0.05 });
			obs.observe(p);
		});
	}
	drawPaths();

	/* Hero choreography: workspace connects, AI panel reveals, result resolves */
	var stage = $(".abx-stage");
	if (stage && canAnimate && stage.animate) {
		var E = "cubic-bezier(0.16,1,0.3,1)";
		var win = $(".abx-win--main", stage), ai = $(".abx-win--ai", stage), chip = $(".abx-win--chip", stage);
		if (win) win.animate([{ opacity: 0, transform: "translateY(24px) scale(.98)" }, { opacity: 1, transform: "none" }], { duration: 900, easing: E, fill: "backwards" });
		if (ai) ai.animate([{ opacity: 0, transform: "translateX(32px)" }, { opacity: 1, transform: "none" }], { duration: 650, delay: 900, easing: E, fill: "backwards" });
		if (chip) chip.animate([{ opacity: 0, transform: "translateY(-10px)" }, { opacity: 1, transform: "none" }], { duration: 500, delay: 1800, easing: E, fill: "backwards" });

		/* Pointer depth on decorative layers only, fine pointers only */
		if (window.matchMedia("(pointer: fine)").matches) {
			var layers = $$("[data-depth]", stage), raf = 0, tx = 0, ty = 0;
			stage.addEventListener("pointermove", function (ev) {
				var r = stage.getBoundingClientRect();
				tx = (ev.clientX - r.left) / r.width - 0.5; ty = (ev.clientY - r.top) / r.height - 0.5;
				if (!raf) raf = requestAnimationFrame(apply);
			});
			stage.addEventListener("pointerleave", function () { tx = ty = 0; if (!raf) raf = requestAnimationFrame(apply); });
			function apply() {
				raf = 0;
				layers.forEach(function (l) { var d = +l.dataset.depth || 6; l.style.transform = "translate3d(" + (tx * d) + "px," + (ty * d) + "px,0)"; });
			}
			layers.forEach(function (l) { l.style.transition = "transform 240ms cubic-bezier(0.4,0,0.2,1)"; });
		}
	}

	/* Desktop dropdowns: click or Enter, Escape closes, arrow keys move */
	var triggers = $$("[data-menu]");
	function closeAll(except) {
		triggers.forEach(function (t) {
			if (t === except) return;
			t.setAttribute("aria-expanded", "false");
			var m = doc.getElementById(t.getAttribute("aria-controls")); if (m) m.classList.remove("is-open");
		});
	}
	triggers.forEach(function (t) {
		var menu = doc.getElementById(t.getAttribute("aria-controls"));
		if (!menu) return;
		function open(focusFirst) {
			closeAll(t); t.setAttribute("aria-expanded", "true"); menu.classList.add("is-open");
			if (focusFirst) { var f = $("a", menu); if (f) f.focus(); }
		}
		function close(ret) { t.setAttribute("aria-expanded", "false"); menu.classList.remove("is-open"); if (ret) t.focus(); }
		t.addEventListener("click", function () { t.getAttribute("aria-expanded") === "true" ? close() : open(false); });
		t.addEventListener("keydown", function (e) { if (e.key === "ArrowDown") { e.preventDefault(); open(true); } });
		menu.addEventListener("keydown", function (e) {
			var links = $$("a", menu), i = links.indexOf(doc.activeElement);
			if (e.key === "Escape") { e.preventDefault(); close(true); }
			else if (e.key === "ArrowDown") { e.preventDefault(); links[(i + 1) % links.length].focus(); }
			else if (e.key === "ArrowUp") { e.preventDefault(); links[(i - 1 + links.length) % links.length].focus(); }
		});
		menu.addEventListener("click", function (e) { if (e.target.closest("a")) close(); });
		var item = t.parentElement, hoverT;
		if (window.matchMedia("(hover: hover)").matches) {
			item.addEventListener("mouseenter", function () { clearTimeout(hoverT); open(false); });
			item.addEventListener("mouseleave", function () { hoverT = setTimeout(close, 160); });
		}
		item.addEventListener("focusout", function (e) { if (!item.contains(e.relatedTarget)) close(); });
	});
	doc.addEventListener("click", function (e) { if (!e.target.closest(".abx-nav__item")) closeAll(); });
	doc.addEventListener("keydown", function (e) { if (e.key === "Escape") closeAll(); });

	/* Mobile menu */
	var burger = $(".abx-burger"), mobile = $("#abx-mobile");
	if (burger && mobile) {
		function setMobile(open) {
			burger.setAttribute("aria-expanded", open ? "true" : "false");
			burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
			$(".abx-ico-open", burger).hidden = open; $(".abx-ico-close", burger).hidden = !open;
			mobile.classList.toggle("is-open", open); doc.body.classList.toggle("abx-menu-open", open);
			if (open) { mobile.removeAttribute("inert"); var f = $("summary, a", mobile); if (f) f.focus(); }
			else mobile.setAttribute("inert", "");
		}
		mobile.setAttribute("inert", "");
		burger.addEventListener("click", function () { setMobile(burger.getAttribute("aria-expanded") !== "true"); });
		mobile.addEventListener("click", function (e) { if (e.target.closest("a")) setMobile(false); });
		doc.addEventListener("keydown", function (e) { if (e.key === "Escape" && mobile.classList.contains("is-open")) { setMobile(false); burger.focus(); } });
		window.addEventListener("resize", function () { if (window.innerWidth > 1080 && mobile.classList.contains("is-open")) setMobile(false); });
	}

	/* Abenext AI tabs (WAI-ARIA tabs pattern) */
	$$("[role=tablist]").forEach(function (list) {
		var tabs = $$("[role=tab]", list);
		function select(tab, focus) {
			tabs.forEach(function (t) {
				var on = t === tab; t.setAttribute("aria-selected", on ? "true" : "false"); t.tabIndex = on ? 0 : -1;
				var p = doc.getElementById(t.getAttribute("aria-controls")); if (p) p.hidden = !on;
			});
			if (focus) tab.focus();
			var panel = doc.getElementById(tab.getAttribute("aria-controls"));
			var flow = panel && panel.querySelector(".abx-flow, .abx-wf-wrap");
			if (flow && canAnimate) {
				flow.classList.remove("is-run"); panel.classList.remove("is-in"); void flow.offsetWidth;
				flow.classList.add("is-run"); panel.classList.add("is-in");
			}
			if (panel && panel.classList.contains("abx-pdetail")) {
				var top = panel.getBoundingClientRect().top, hh = header ? header.offsetHeight : 80;
				if (top < hh || top > window.innerHeight * 0.55) {
					window.scrollTo({ top: window.scrollY + top - hh - 16, behavior: canAnimate ? "smooth" : "auto" });
				}
				if (window.abxSyncFlows) window.abxSyncFlows();
			}
			if (panel && canAnimate && panel.animate && !panel.classList.contains("abx-pdetail")) panel.animate([{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }], { duration: 240, easing: "cubic-bezier(0.16,1,0.3,1)" });
		}
		function selectLinkedProduct() {
			var hash = window.location.hash;
			if (!/^#mod-[a-z-]+$/.test(hash)) return;
			var linked = tabs.find(function (t) { return "#" + t.id === hash; });
			if (linked) select(linked);
		}
		window.addEventListener("hashchange", selectLinkedProduct);
		selectLinkedProduct();
		tabs.forEach(function (t, i) {
			t.addEventListener("click", function () { select(t); });
			t.addEventListener("keydown", function (e) {
				var n = null, horiz = list.getAttribute("aria-orientation") !== "vertical" || window.innerWidth <= 960;
				if (e.key === (horiz ? "ArrowRight" : "ArrowDown")) n = tabs[(i + 1) % tabs.length];
				if (e.key === (horiz ? "ArrowLeft" : "ArrowUp")) n = tabs[(i - 1 + tabs.length) % tabs.length];
				if (e.key === "Home") n = tabs[0]; if (e.key === "End") n = tabs[tabs.length - 1];
				if (n) { e.preventDefault(); select(n, true); }
			});
		});
	});

	/* How we work: the process plays step by step while it is on screen. Each step's line keeps the time. */
	var proc = $("[data-proc]"), procBtn = $("[data-proc-toggle]");
	if (proc && canAnimate) {
		var steps = $$(".abx-proc__step", proc), stepNow = -1;
		function goStep(n) {
			stepNow = n;
			steps.forEach(function (s, i) { s.classList.toggle("is-done", i < n); s.classList.toggle("is-now", i === n); });
		}
		function setProc(on) {
			proc.classList.toggle("is-off", !on);
			procBtn.setAttribute("aria-pressed", on ? "false" : "true");
			$("svg", procBtn).innerHTML = on ? '<rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/>' : '<path d="M7 5v14l12-7z"/>';
			$("span", procBtn).textContent = on ? "Pause" : "Play";
		}
		proc.classList.add("is-playing"); procBtn.hidden = false; setProc(true);
		procBtn.addEventListener("click", function () { setProc(proc.classList.contains("is-off")); });
		proc.addEventListener("animationend", function (e) {
			if (e.animationName !== "abx-fill" && e.animationName !== "abx-fill-y") return;
			/* After the last step the finished path stays for a moment, then it starts again */
			if (stepNow < steps.length - 1) goStep(stepNow + 1);
			else { goStep(steps.length); setTimeout(function () { goStep(0); }, 2500); }
		});
		new IntersectionObserver(function (en) {
			var on = en[en.length - 1].isIntersecting;
			proc.classList.toggle("is-running", on);
			if (on && stepNow < 0) goStep(0);
		}, { threshold: 0.3 }).observe(proc);
	}

	/* Contact form: posts to the server, confirms only after the server does */
	var form = $("#abx-enquiry");
	if (form) {
		var status = $("#abx-form-status"), btn = $("button[type=submit]", form);
		function showStatus(ok, msg) {
			status.hidden = false;
			status.className = "abx-status " + (ok ? "abx-status--ok" : "abx-status--err");
			$(".abx-status__text", status).textContent = msg;
			$(".abx-ico-ok", status).hidden = !ok; $(".abx-ico-err", status).hidden = ok;
			status.focus();
		}
		function fieldError(name, msg) {
			var el = form.elements[name], err = doc.getElementById("err-" + name);
			if (!el) return;
			el.setAttribute("aria-invalid", msg ? "true" : "false");
			if (err) err.textContent = msg || "";
		}
		function validate() {
			var ok = true, first = null;
			[["full_name", "Please enter your name."], ["email", "Please enter your work email."], ["message", "Please tell us a little about what you need."]].forEach(function (f) {
				var v = (form.elements[f[0]].value || "").trim(), m = v ? "" : f[1];
				if (f[0] === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m = "Please enter a valid email address.";
				fieldError(f[0], m); if (m) { ok = false; first = first || form.elements[f[0]]; }
			});
			if (first) first.focus();
			return ok;
		}
		form.addEventListener("submit", function (e) {
			e.preventDefault();
			if (!validate()) return;
			var data = new FormData(form), body = new URLSearchParams();
			data.forEach(function (v, k) { body.append(k, v); });
			btn.disabled = true; var label = btn.querySelector("span"), orig = label.textContent; label.textContent = "Sending…";
			fetch("/api/method/abenext_website.api.submit_enquiry", {
				method: "POST",
				headers: { "Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded", "X-Frappe-CSRF-Token": form.dataset.csrf || "" },
				body: body.toString(), credentials: "same-origin"
			}).then(function (r) {
				return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, status: r.status, j: j }; });
			}).then(function (res) {
				if (res.ok && res.j.message && res.j.message.ok) {
					form.reset();
					showStatus(true, "Thank you. Your enquiry has reached our team, and we'll reply to your email soon.");
				} else if (res.status === 429) {
					showStatus(false, "Too many enquiries were sent from this connection. Please try again in an hour.");
				} else {
					var msg = "We couldn't send your enquiry. Please check the details and try again.";
					try { if (res.j._server_messages) msg = JSON.parse(JSON.parse(res.j._server_messages)[0]).message.replace(/<[^>]+>/g, ""); } catch (x) {}
					showStatus(false, msg);
				}
			}).catch(function () {
				showStatus(false, "We couldn't reach the server. Please check your connection and try again.");
			}).then(function () { btn.disabled = false; label.textContent = orig; });
		});
	}

	/* ---------- Customer portal forms (/portal) ----------
	   Each form names its server method in data-portal (a submit button may override it with data-method).
	   Success: data-done="code" shows the activation code; data-next goes to that page; otherwise reload. */
	function portalStatus(form, ok, msg) {
		var st = $(".abx-status", form);
		if (!st) { if (!ok) window.alert(msg); return; }
		st.hidden = false;
		st.className = "abx-status " + (ok ? "abx-status--ok" : "abx-status--err");
		$(".abx-status__text", st).textContent = msg;
		$(".abx-ico-ok", st).hidden = !ok; $(".abx-ico-err", st).hidden = ok;
		st.focus();
	}
	function serverMessage(j, fallback) {
		try {
			if (j._server_messages) return JSON.parse(JSON.parse(j._server_messages)[0]).message.replace(/<[^>]+>/g, "");
		} catch (x) {}
		return (j && typeof j.exception === "string" && j.exception.split(": ").slice(1).join(": ")) || fallback;
	}
	/* Asks before something that can't be undone. The first sentence becomes the title. */
	function ask(question, submitter, yes) {
		var box = $("#abx-ask");
		if (!box || typeof box.showModal !== "function") { if (window.confirm(question)) yes(); return; }
		var cut = question.indexOf("?") + 1, go = $('[data-ask="yes"]', box), ok = false;
		$("h2", box).textContent = question.slice(0, cut); $("p", box).textContent = question.slice(cut).trim();
		$("span", go).textContent = submitter ? submitter.textContent.trim() : "Continue";
		box.onclick = function (e) {
			var b = e.target.closest("[data-ask]");
			if (b || e.target === box) { ok = !!b && b.dataset.ask === "yes"; box.close(); }
		};
		box.onclose = function () { if (ok) yes(); };
		box.showModal();
	}
	$$("form[data-portal]").forEach(function (form) {
		form.addEventListener("submit", function (e) {
			e.preventDefault();
			var submitter = e.submitter || $("button[type=submit]", form);
			var question = (submitter && submitter.dataset.confirmRotate) || form.dataset.confirm;
			if (question && form.dataset.confirmed !== "1") {
				ask(question, submitter, function () { form.dataset.confirmed = "1"; form.requestSubmit(submitter); });
				return;
			}
			delete form.dataset.confirmed;
			var missing = $$("[required]", form).filter(function (el) { return el.type === "checkbox" ? !el.checked : !String(el.value || "").trim(); });
			$$("[aria-invalid]", form).forEach(function (el) { el.removeAttribute("aria-invalid"); });
			if (missing.length) {
				missing.forEach(function (el) { el.setAttribute("aria-invalid", "true"); });
				missing[0].focus();
				portalStatus(form, false, "Please fill in the highlighted fields.");
				return;
			}
			var method = (submitter && submitter.dataset.method) || form.dataset.portal;
			var label = submitter && submitter.querySelector("span"), orig = label ? label.textContent : "";
			$$("button", form).forEach(function (b) { b.disabled = true; });
			if (label) label.textContent = "Working…";
			fetch("/api/method/" + method, {
				method: "POST",
				headers: { "Accept": "application/json", "X-Frappe-CSRF-Token": form.dataset.csrf || "" },
				body: new FormData(form), credentials: "same-origin"
			}).then(function (r) {
				return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, status: r.status, j: j }; });
			}).then(function (res) {
				if (!res.ok) {
					var fallback = res.status === 403 ? "Your session has ended. Please sign in again." : "That didn't work. Please check the details and try again.";
					portalStatus(form, false, serverMessage(res.j, fallback));
					return;
				}
				var m = res.j.message || {};
				if (form.dataset.done === "code" && m.code) {
					var box = $(".abx-code", form);
					$("[data-code]", box).textContent = m.code;
					$("[data-code-site]", box).textContent = m.site_domain;
					var st = $(".abx-status", form); if (st) st.hidden = true;
					box.hidden = false;
					$("[data-copy]", box).focus();
					return;
				}
				if (form.dataset.done === "redirect" && m.redirect) {
					window.location.assign(m.redirect);
					return;
				}
				if (form.dataset.done === "secret" && m.signing_secret) {
					var sb = $(".abx-code", form);
					$$("[data-secret-field]", sb).forEach(function (el) { el.textContent = m[el.dataset.secretField] || ""; });
					var st2 = $(".abx-status", form); if (st2) st2.hidden = true;
					sb.hidden = false;
					$("[data-copy]", sb).focus();
					return;
				}
				portalStatus(form, true, "Done. Updating…");
				window.location.assign(form.dataset.next || window.location.href);
			}).catch(function () {
				portalStatus(form, false, "We couldn't reach the server. Please check your connection and try again.");
			}).then(function () {
				$$("button", form).forEach(function (b) { b.disabled = false; });
				if (label) label.textContent = orig;
			});
		});
	});
	$$("[data-copy]").forEach(function (btn) {
		btn.addEventListener("click", function () {
			var code = $("code", btn.parentNode).textContent, label = btn.querySelector("span");
			function done() { label.textContent = "Copied"; setTimeout(function () { label.textContent = "Copy"; }, 1800); }
			if (navigator.clipboard) navigator.clipboard.writeText(code).then(done, function () {});
		});
	});

	/* ---------- Sign in / create account (/login) ----------
	   Posts to Frappe's own endpoints: login (with two-factor), sign_up, reset_password, send_login_link. */
	var auth = $("#abx-auth");
	if (auth) {
		var authStatus = $("#auth-status", auth), tabs = $(".abx-auth__tabs", auth), tmpId = null;
		function say(ok, msg) {
			if (!msg) { authStatus.hidden = true; return; }
			authStatus.hidden = false;
			authStatus.className = "abx-status " + (ok ? "abx-status--ok" : "abx-status--err");
			$(".abx-status__text", authStatus).textContent = msg;
			$(".abx-ico-ok", authStatus).hidden = !ok; $(".abx-ico-err", authStatus).hidden = ok;
		}
		function show(view, focus) {
			if (!$('[data-panel="' + view + '"]', auth)) view = "login";
			$$("[data-panel]", auth).forEach(function (p) { p.hidden = p.dataset.panel !== view; });
			if (tabs) {
				tabs.dataset.active = view === "signup" ? "signup" : "login";
				$$("[role=tab]", tabs).forEach(function (t) {
					var on = t.dataset.view === tabs.dataset.active;
					t.setAttribute("aria-selected", on ? "true" : "false"); t.tabIndex = on ? 0 : -1;
				});
				tabs.hidden = view === "otp";
			}
			say(true, "");
			if (focus !== false) { var f = $('[data-panel="' + view + '"] input', auth); if (f) f.focus(); }
		}
		function redirectTarget(data) {
			var q = new URLSearchParams(window.location.search).get("redirect-to") || "";
			var safe = q && q.charAt(0) === "/" && q.charAt(1) !== "/" ? q : "";
			if (safe) return safe;
			if (data.message === "No App") return auth.dataset.home || data.home_page || "/";
			return data.home_page || "/app";
		}
		function messageFrom(j, fallback) {
			try {
				if (j._server_messages) return JSON.parse(JSON.parse(j._server_messages)[0]).message.replace(/<[^>]+>/g, "");
			} catch (x) {}
			return fallback;
		}
		function post(method, data) {
			var body = new URLSearchParams();
			Object.keys(data).forEach(function (k) { if (data[k] != null) body.append(k, data[k]); });
			return fetch("/api/method/" + method, {
				method: "POST", credentials: "same-origin",
				headers: { "Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded" },
				body: body.toString()
			}).then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, status: r.status, j: j }; }); });
		}
		var handlers = {
			login: function (d) {
				return post("login", { usr: d.usr.trim(), pwd: d.pwd }).then(function (res) {
					if (res.ok && res.j.verification && res.j.message !== "Logged In") {
						tmpId = res.j.tmp_id;
						var v = res.j.verification;
						$("[data-otp-prompt]", auth).textContent = v.prompt || (v.method === "OTP App" ? "Enter the code from your authenticator app." : "Enter the verification code we sent you.");
						var qr = $("[data-otp-qr]", auth);
						if (v.setup && v.qrcode) { qr.innerHTML = v.qrcode; qr.hidden = false; } else { qr.hidden = true; }
						show("otp"); return;
					}
					if (res.ok && (res.j.message === "Logged In" || res.j.message === "No App")) {
						say(true, "Signed in. Taking you there…");
						window.location.assign(redirectTarget(res.j)); return true;
					}
					say(false, res.status === 401 || res.status === 417 ? "That email and password don't match." : res.status === 429 ? "Too many attempts. Please wait a few minutes and try again." : messageFrom(res.j, "We couldn't sign you in. Please try again."));
				});
			},
			otp: function (d) {
				return post("login", { cmd: "login", otp: d.otp.trim(), tmp_id: tmpId }).then(function (res) {
					if (res.ok && (res.j.message === "Logged In" || res.j.message === "No App")) {
						say(true, "Verified. Taking you there…"); window.location.assign(redirectTarget(res.j)); return true;
					}
					say(false, messageFrom(res.j, "That code didn't work. Please try again."));
				});
			},
			signup: function (d) {
				return post("frappe.core.doctype.user.user.sign_up", { email: d.email.trim(), full_name: d.full_name.trim(), redirect_to: auth.dataset.home || "/" }).then(function (res) {
					var m = res.j.message;
					if (res.ok && m && +m[0] === 1) { say(true, (m[1] || "Please check your email to finish creating your account.").replace(/<[^>]+>/g, "")); return; }
					if (res.ok && m && +m[0] === 0) { say(false, String(m[1] || "").replace(/<[^>]+>/g, "") + (String(m[1]).indexOf("Already") === 0 ? " Sign in, or reset your password." : "")); return; }
					say(false, res.status === 429 ? "Too many sign-ups from this connection. Please try again later." : messageFrom(res.j, "We couldn't create your account. Please try again."));
				});
			},
			forgot: function (d) {
				return post("frappe.core.doctype.user.user.reset_password", { user: d.user.trim() }).then(function (res) {
					if (res.status === 429) { say(false, "Too many requests. Please try again later."); return; }
					say(true, "If an account exists for that email, we've sent a link to reset the password.");
				});
			},
			"email-link": function (d) {
				return post("frappe.www.login.send_login_link", { email: d.email.trim() }).then(function (res) {
					if (res.status === 429) { say(false, "Too many requests. Please try again later."); return; }
					say(true, "If an account exists for that email, we've sent a sign-in link.");
				});
			}
		};
		$$("form[data-action]", auth).forEach(function (form) {
			form.addEventListener("submit", function (e) {
				e.preventDefault();
				var missing = $$("[required]", form).filter(function (el) { return !el.value.trim(); });
				$$("[aria-invalid]", form).forEach(function (el) { el.removeAttribute("aria-invalid"); });
				if (missing.length) { missing.forEach(function (el) { el.setAttribute("aria-invalid", "true"); }); missing[0].focus(); say(false, "Please fill in the highlighted fields."); return; }
				var email = form.querySelector("input[type=email]");
				if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim())) { email.setAttribute("aria-invalid", "true"); email.focus(); say(false, "Please enter a valid email address."); return; }
				var data = {}; new FormData(form).forEach(function (v, k) { data[k] = v; });
				var btn = $(".abx-auth__submit", form); btn.disabled = true; btn.classList.add("is-busy");
				handlers[form.dataset.action](data).then(function (leaving) {
					if (!leaving) { btn.disabled = false; btn.classList.remove("is-busy"); }
				}, function () {
					say(false, "We couldn't reach the server. Please check your connection and try again.");
					btn.disabled = false; btn.classList.remove("is-busy");
				});
			});
		});
		$$("[data-view]", auth).forEach(function (el) {
			el.addEventListener("click", function (e) {
				e.preventDefault();
				var v = el.dataset.view; history.replaceState(null, "", "#" + v); show(v);
			});
		});
		if (tabs) tabs.addEventListener("keydown", function (e) {
			if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
			var next = tabs.dataset.active === "login" ? "signup" : "login";
			history.replaceState(null, "", "#" + next); show(next, false); $('[data-view="' + next + '"]', tabs).focus();
		});
		$$("[data-toggle-pwd]", auth).forEach(function (b) {
			b.addEventListener("click", function () {
				var input = doc.getElementById(b.dataset.togglePwd), on = input.type === "password";
				input.type = on ? "text" : "password"; input.setAttribute("data-pwd", "1");
				b.textContent = on ? "Hide" : "Show"; b.setAttribute("aria-pressed", on ? "true" : "false");
				b.setAttribute("aria-label", on ? "Hide password" : "Show password");
			});
		});
		function fromHash(focus) {
			var v = (window.location.hash || "#login").slice(1);
			show(v === "signup" && auth.dataset.signup !== "1" ? "login" : v, focus);
		}
		window.addEventListener("hashchange", function () { fromHash(true); });
		fromHash(false);
	}

	/* ---------- Pricing: period and currency switches (/pricing) ---------- */
	var pricing = $(".abx-pricing"), toggles = $("#abx-pricing-toggles");
	if (pricing && toggles) {
		toggles.hidden = false;
		function applyPricing() {
			var cur = pricing.dataset.currency, per = pricing.dataset.period;
			$$("[data-cur]", pricing).forEach(function (el) { el.hidden = !(el.dataset.cur === cur && el.dataset.per === per); });
			$$("[data-period-input]", pricing).forEach(function (el) { el.value = per; });
			$$("[data-period]", toggles).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.period === per ? "true" : "false"); });
			$$("[data-currency]", toggles).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.currency === cur ? "true" : "false"); });
		}
		toggles.addEventListener("click", function (e) {
			var b = e.target.closest("button"); if (!b) return;
			if (b.dataset.period) pricing.dataset.period = b.dataset.period;
			if (b.dataset.currency) pricing.dataset.currency = b.dataset.currency;
			applyPricing();
		});
		$$(".abx-price-card__plans input", pricing).forEach(function (r) {
			r.addEventListener("change", function () {
				var card = r.closest(".abx-price-card");
				$$("[data-plan-price]", card).forEach(function (el) { el.hidden = el.dataset.planPrice !== r.value; });
			});
		});
		applyPricing();
	}

	/* ---------- Set or change a password (/update-password), over Frappe's update_password ---------- */
	var sp = $("#abx-setpwd");
	if (sp) {
		var spForm = $("form", sp), spKey = new URLSearchParams(window.location.search).get("key") || "";
		var pNew = spForm.elements.new_password, pAgain = spForm.elements.confirm_password, pOld = spForm.elements.old_password;
		var meter = $(".abx-setpwd__meter", sp), hint = $("#sp-hint", sp), match = $("#sp-match", sp), hintText = hint.textContent, spTimer = null, spAsk = 0;
		function spShow(state) {
			$$("[data-sp]", sp).forEach(function (el) { el.hidden = el.dataset.sp !== state; });
			$('[data-sp="' + state + '"]', sp).focus();
		}
		function spPost(method, data) {
			return fetch("/api/method/frappe.core.doctype.user.user." + method, {
				method: "POST", credentials: "same-origin",
				headers: { "Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded", "X-Frappe-CSRF-Token": sp.dataset.csrf || "" },
				body: new URLSearchParams(data).toString()
			}).then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, status: r.status, j: j }; }); });
		}
		/* The site's own password rules decide; without rules Frappe answers with nothing and no meter shows. */
		function strength() {
			var ask = ++spAsk;
			if (!pNew.value) { meter.hidden = true; hint.textContent = hintText; return; }
			spPost("test_password_strength", { new_password: pNew.value }).then(function (res) {
				var m = res.j.message, f = m && m.feedback;
				if (ask !== spAsk || !res.ok || !f) return;
				var good = !!f.password_policy_validation_passed;
				meter.hidden = false; meter.dataset.score = Math.max(1, Math.min(4, +m.score || 1)); meter.classList.toggle("is-good", good);
				hint.textContent = good ? "Good password." : (f.warning || (f.suggestions || [])[0] || "Make it longer, or add numbers and symbols.");
			}, function () {});
		}
		function matches() {
			var on = pAgain.value && pNew.value, same = pAgain.value === pNew.value;
			match.textContent = on ? (same ? "The passwords match." : "The passwords don't match yet.") : "";
			match.classList.toggle("is-good", !!(on && same));
		}
		pNew.addEventListener("input", function () { clearTimeout(spTimer); spTimer = setTimeout(strength, 350); matches(); });
		pAgain.addEventListener("input", matches);
		$$("[data-toggle-pwd]", sp).forEach(function (b) {
			var what = b.getAttribute("aria-label").replace("Show ", "");
			b.addEventListener("click", function () {
				var input = doc.getElementById(b.dataset.togglePwd), on = input.type === "password";
				input.type = on ? "text" : "password"; input.setAttribute("data-pwd", "1");
				b.textContent = on ? "Hide" : "Show"; b.setAttribute("aria-pressed", on ? "true" : "false");
				b.setAttribute("aria-label", (on ? "Hide " : "Show ") + what);
			});
		});
		/* Frappe's "My Account" and home page become the customer portal; anything outside this site is ignored. */
		function spNext(to) {
			try {
				var u = new URL(/^(https?:)?\//.test(to || "") ? to : "/" + (to || ""), window.location.origin);
				if (u.origin !== window.location.origin || /^\/(me|home|index)?$/.test(u.pathname)) return sp.dataset.home;
				return u.pathname + u.search + u.hash;
			} catch (x) { return sp.dataset.home; }
		}
		function spError(field, msg) { field.setAttribute("aria-invalid", "true"); portalStatus(spForm, false, msg); field.focus(); }
		spForm.addEventListener("submit", function (e) {
			e.preventDefault();
			$$("[aria-invalid]", spForm).forEach(function (el) { el.removeAttribute("aria-invalid"); });
			if (pOld && !pOld.value) return spError(pOld, "Enter your current password.");
			if (!pNew.value) return spError(pNew, "Enter a new password.");
			if (pOld && pOld.value === pNew.value) return spError(pNew, "The new password has to be different from the current one.");
			if (pNew.value !== pAgain.value) return spError(pAgain, "The two passwords don't match.");
			var btn = $(".abx-auth__submit", spForm); btn.disabled = true; btn.classList.add("is-busy");
			var data = { new_password: pNew.value, logout_all_sessions: 1 };
			if (spKey) data.key = spKey; else data.old_password = pOld.value;
			spPost("update_password", data).then(function (res) {
				if (res.ok && res.j.message) {
					var next = spNext(res.j.message);
					spForm.reset(); $("[data-sp-next]", sp).href = next; spShow("done");
					setTimeout(function () { window.location.assign(next); }, 1400);
					return;
				}
				btn.disabled = false; btn.classList.remove("is-busy");
				if (res.status === 410) { spForm.reset(); spShow("link"); return; }
				if (res.status === 401 && pOld) return spError(pOld, "Your current password isn't right.");
				if (res.status === 429) return portalStatus(spForm, false, "Too many attempts. Please wait a few minutes and try again.");
				spError(pNew, serverMessage(res.j, "We couldn't save your password. Please try again."));
			}, function () {
				btn.disabled = false; btn.classList.remove("is-busy");
				portalStatus(spForm, false, "We couldn't reach the server. Please check your connection and try again.");
			});
		});
	}

	/* ---------- Checkout (/checkout): steps over the portal's own server functions ---------- */
	var co = $("#abx-checkout");
	if (co) {
		var site = "", siteLater = false;
		function step(n, quiet) {
			co.dataset.step = n;
			$$("[data-co-step]", co).forEach(function (s) { s.hidden = +s.dataset.coStep !== n; });
			$$("[data-step-dot]").forEach(function (d) {
				var k = +d.dataset.stepDot;
				d.className = k < n ? "is-done" : k === n ? "is-current" : "";
				if (k === n) d.setAttribute("aria-current", "step"); else d.removeAttribute("aria-current");
			});
			var h = $('[data-co-step="' + n + '"] h1', co); if (h && !quiet) { h.tabIndex = -1; h.focus({ preventScroll: true }); window.scrollTo({ top: 0, behavior: canAnimate ? "smooth" : "auto" }); }
		}
		function coStatus(form, ok, msg) { portalStatus(form, ok, msg); }
		function call(method, data) {
			var body = new FormData(); Object.keys(data).forEach(function (k) { if (data[k] != null) body.append(k, data[k]); });
			return fetch("/api/method/" + method, { method: "POST", credentials: "same-origin", headers: { "Accept": "application/json", "X-Frappe-CSRF-Token": co.dataset.csrf || "" }, body: body })
				.then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, status: r.status, j: j }; }); });
		}
		function busy(form, on) { $$("button", form).forEach(function (b) { b.disabled = on; }); var s = $("button[type=submit]", form); if (s) s.classList.toggle("is-busy", on); }
		function missing(form) {
			var m = $$("[required]", form).filter(function (el) { return el.type === "checkbox" ? !el.checked : !String(el.value || "").trim(); });
			$$("[aria-invalid]", form).forEach(function (el) { el.removeAttribute("aria-invalid"); });
			m.forEach(function (el) { el.setAttribute("aria-invalid", "true"); });
			if (m.length) { m[0].focus(); coStatus(form, false, "Please complete the highlighted fields."); }
			return m.length > 0;
		}
		var later = $("[data-site-later]", co), siteInput = $("[data-site-input]", co), summarySite = $("[data-summary-site]");
		function syncSite() {
			siteLater = later && later.checked; site = siteLater ? "" : (siteInput ? siteInput.value.trim() : "");
			if (siteInput) siteInput.disabled = siteLater;
			if (summarySite) summarySite.textContent = site || "Not set yet";
		}
		if (later) later.addEventListener("change", syncSite);
		if (siteInput) siteInput.addEventListener("input", syncSite);
		syncSite();
		$$("[data-co-period]").forEach(function (b) {
			b.addEventListener("click", function () {
				co.dataset.period = b.dataset.coPeriod;
				$$("[data-co-period]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
				$$("[data-co-price]").forEach(function (x) { x.hidden = x.dataset.coPrice !== co.dataset.period; });
			});
		});
		var back = $("[data-co-back]", co); if (back) back.addEventListener("click", function () { step(2); });

		/* Account created: a popup says what to do next. The line in the form stays for after it is closed. */
		function mailSent(form, email) {
			var pop = $("#co-mail", co), note = "Check your email: the link sets your password and brings you back here.", edit = false;
			if (!pop || typeof pop.showModal !== "function") { coStatus(form, true, note); return; }
			$("[data-pop-email]", pop).textContent = email;
			$(".abx-status", form).hidden = true;
			pop.onclick = function (e) {
				edit = !!e.target.closest("[data-pop-edit]");
				if (edit || e.target === pop || e.target.closest("[data-pop-close]")) pop.close();
			};
			pop.onclose = function () {
				if (edit) { form.elements.email.focus(); form.elements.email.select(); } else coStatus(form, true, note);
			};
			pop.showModal();
		}
		var forms = {
			signup: function (form) {
				var here = window.location.pathname + window.location.search;
				return call("frappe.core.doctype.user.user.sign_up", { email: form.elements.email.value.trim(), full_name: form.elements.full_name.value.trim(), redirect_to: here }).then(function (res) {
					var m = res.j.message;
					if (res.ok && m && +m[0] === 1) { mailSent(form, form.elements.email.value.trim()); return; }
					if (res.ok && m && +m[0] === 0) { coStatus(form, false, String(m[1] || "") + ". Sign in instead, and we'll bring you back."); return; }
					coStatus(form, false, serverMessage(res.j, "We couldn't create your account. Please try again."));
				});
			},
			company: function (form) {
				syncSite();
				if (!siteLater && site && !/^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}$/i.test(site.replace(/^https?:\/\//, "").split("/")[0])) {
					siteInput.setAttribute("aria-invalid", "true"); siteInput.focus(); coStatus(form, false, "Enter your ERPNext site's domain, for example erp.example.com."); return Promise.resolve();
				}
				if (!siteLater && !site) { siteInput.setAttribute("aria-invalid", "true"); siteInput.focus(); coStatus(form, false, form.querySelector("[data-site-later]") ? "Enter your site, or tick \"My site isn't ready yet\"." : "Enter the ERPNext site you'll use it on, for example erp.example.com."); return Promise.resolve(); }
				if (co.dataset.hasCustomer === "1") { step(3); return Promise.resolve(); }
				var d = {}; ["company_name", "country", "address_line", "city", "phone", "tax_id", "billing_email"].forEach(function (k) { if (form.elements[k]) d[k] = form.elements[k].value.trim(); });
				if (form.elements.accept_terms) d.accept_terms = form.elements.accept_terms.checked ? 1 : 0;
				return call("abenext_server.customer_portal.portal.register_account", d).then(function (res) {
					if (res.ok) { co.dataset.hasCustomer = "1"; step(3); return; }
					coStatus(form, false, serverMessage(res.j, "We couldn't save your company details. Please check them and try again."));
				});
			},
			confirm: function (form) {
				var mode = (form.querySelector("input[name=mode]:checked") || {}).value || "subscribe";
				var terms = form.elements.accept_terms;
				var d = { plan: co.dataset.plan, site_domain: site || null, accept_terms: terms && terms.checked ? 1 : 0, request_id: co.dataset.request };
				if (mode === "subscribe") d.billing_period = co.dataset.period;
				var method = "abenext_server.customer_portal.portal." + (mode === "trial" ? "start_trial" : "subscribe");
				return call(method, d).then(function (res) {
					if (res.ok) {
						var m = res.j.message || {};
						coStatus(form, true, mode === "trial" ? "Your trial has started. Taking you to your account…" : "Your invoice is ready. Taking you there…");
						window.location.assign(m.invoice ? "/portal/invoice?name=" + encodeURIComponent(m.invoice) : "/portal");
						return true;
					}
					coStatus(form, false, res.status === 403 ? "Your session has ended. Please sign in again." : serverMessage(res.j, "That didn't work. Please try again."));
				});
			}
		};
		$$("form[data-co]", co).forEach(function (form) {
			form.addEventListener("submit", function (e) {
				e.preventDefault();
				if (missing(form)) return;
				busy(form, true);
				forms[form.dataset.co](form).then(function (leaving) { if (!leaving) busy(form, false); }, function () {
					coStatus(form, false, "We couldn't reach the server. Please check your connection and try again."); busy(form, false);
				});
			});
		});
		step(+co.dataset.step || 1, true);
	}

	/* ---------- Colour and motion layer ---------- */

	/* Status rows resolve one by one: "Checking" -> final state. Final state is in the HTML. */
	function runRows(box, startDelay) {
		var timers = [];
		$$(".abx-row em", box).forEach(function (em, i) {
			if (!em.dataset.cls) { em.dataset.cls = em.className; em.dataset.txt = em.textContent; }
			em.className = "wait"; em.textContent = "Checking";
			em.parentElement.classList.remove("is-done");
			timers.push(setTimeout(function () {
				em.className = em.dataset.cls; em.textContent = em.dataset.txt;
				em.parentElement.classList.add("is-done");
			}, (startDelay || 500) + i * 520));
		});
		return timers;
	}
	function clearTimers(t) { (t || []).forEach(clearTimeout); }

	var paused = false;
	var pauseBtn = $("[data-pause]");

	/* Rotating headline word */
	var rot = $(".abx-rotator");
	var rotTimer = null;
	if (rot && canAnimate) {
		var words = $$("span", rot), wi = 0;
		rotTimer = setInterval(function () {
			if (paused || document.hidden) return;
			var cur = words[wi]; wi = (wi + 1) % words.length; var nx = words[wi];
			cur.classList.remove("is-on"); cur.classList.add("is-out");
			nx.classList.remove("is-out"); nx.classList.add("is-on");
			setTimeout(function () { cur.classList.remove("is-out"); }, 650);
		}, 2600);
	}

	/* KPI count-up, once */
	if (canAnimate) {
		$$("[data-count]").filter(function (el) { return !el.closest("[data-demo]"); }).forEach(function (el) {
			var to = parseFloat(el.dataset.count), t0 = null, dur = 1400;
			function step(ts) {
				t0 = t0 || ts; var k = Math.min(1, (ts - t0) / dur); k = 1 - Math.pow(1 - k, 3);
				el.textContent = "PKR " + (to * k).toFixed(1) + "M";
				if (k < 1) requestAnimationFrame(step);
			}
			setTimeout(function () { requestAnimationFrame(step); }, 500);
		});
	}

	/* Hero AI panel: cycles Bank Reconciliation -> Audit Watchdog -> Collections Agent */
	var heroStage = $("[data-hero-stage]");
	var sceneTimer = null, rowTimers = [], si = 0;
	var scenes = heroStage ? $$("[data-scene]", heroStage) : [];
	var dots = heroStage ? $$(".abx-dots i", heroStage) : [];
	function showScene(n) {
		clearTimers(rowTimers);
		scenes.forEach(function (sc, k) { sc.hidden = k !== n; sc.classList.remove("is-leaving"); });
		dots.forEach(function (d, k) {
			d.classList.remove("is-on"); void d.offsetWidth; if (k === n) d.classList.add("is-on");
		});
		rowTimers = runRows(scenes[n], 350);
	}
	function nextScene() {
		if (paused || document.hidden) return;
		var cur = scenes[si]; cur.classList.add("is-leaving");
		setTimeout(function () { si = (si + 1) % scenes.length; showScene(si); }, 360);
	}
	if (scenes.length && canAnimate) {
		setTimeout(function () { showScene(0); sceneTimer = setInterval(nextScene, 5500); }, 1100);
		if (pauseBtn) pauseBtn.hidden = false;
	}

	/* Hero workspace: product tabs. Autoplay follows the progress line, so pausing the line pauses the tour. */
	(function () {
		var ws = $("[data-ws]"); if (!ws) return;
		var tabs = $$("[role=tab]", ws), panels = $$("[role=tabpanel]", ws), side = $("[role=tablist]", ws);
		var marker = $(".abx-ws__marker", ws), bar = $("[data-ws-progress]", ws), crumb = $("[data-ws-crumb]", ws);
		var cur = 0, runs = [], raf = 0, ease = "cubic-bezier(0.16,1,0.3,1)";
		var speed = 0.5; /* scales every delay and duration below; time per screen is .abx-ws__progress in abx.css */
		function place() {
			var t = tabs[cur];
			marker.style.width = t.offsetWidth + "px"; marker.style.height = t.offsetHeight + "px";
			marker.style.transform = "translate(" + t.offsetLeft + "px," + t.offsetTop + "px)";
			if (side.scrollWidth > side.clientWidth) side.scrollLeft = t.offsetLeft - (side.clientWidth - t.offsetWidth) / 2;
		}
		function run(el, frames, duration, delay) { runs.push(el.animate(frames, { duration: duration * speed, delay: (delay || 0) * speed, easing: ease, fill: "backwards" })); }
		/* Numbers count up to the text already in the page */
		function count(els) {
			var t0 = null;
			els.forEach(function (el) { if (!el.dataset.final) el.dataset.final = el.textContent; });
			(function step(ts) {
				if (ts) {
					t0 = t0 || ts;
					var k = Math.min(1, (ts - t0) / (900 * speed)), e = 1 - Math.pow(1 - k, 3);
					els.forEach(function (el) {
						el.textContent = k === 1 ? el.dataset.final : el.dataset.final.replace(/[\d,.]+/, function (n) {
							var dec = (n.split(".")[1] || "").length;
							return (parseFloat(n.replace(/,/g, "")) * e).toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec });
						});
					});
					if (k === 1) return;
				}
				raf = requestAnimationFrame(step);
			})();
		}
		/* data-a names the entrance, data-d its delay; the HTML and CSS hold the final state */
		var moves = {
			up: [[{ opacity: 0, transform: "translateY(12px)" }, { opacity: 1, transform: "none" }], 480],
			left: [[{ opacity: 0, transform: "translateX(-14px)" }, { opacity: 1, transform: "none" }], 480],
			right: [[{ opacity: 0, transform: "translateX(14px)" }, { opacity: 1, transform: "none" }], 480],
			pop: [[{ opacity: 0, transform: "scale(.7)" }, { opacity: 1, transform: "none" }], 360],
			grow: [[{ transform: "scaleX(0)" }, { transform: "scaleX(1)" }], 420],
			draw: [[{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], 600],
			wave: [[{ transform: "scaleY(.15)" }, { transform: "scaleY(1)" }, { transform: "scaleY(.4)" }, { transform: "scaleY(.9)" }, { transform: "scaleY(.3)" }, { transform: "scaleY(1)" }], 3200]
		};
		function play(panel, first) {
			var d = first ? 450 : 60;
			$$("[data-a]", panel).forEach(function (el) { var m = moves[el.dataset.a]; if (m) run(el, m[0], m[1], d + (+el.dataset.d || 0)); });
			count($$("[data-num]", panel));
		}
		function restart() { if (!canAnimate) return; bar.classList.remove("is-running"); void bar.offsetWidth; bar.classList.add("is-running"); }
		function select(n, first) {
			runs.forEach(function (a) { a.cancel(); }); runs = []; cancelAnimationFrame(raf);
			$$("[data-num]", panels[cur]).forEach(function (el) { if (el.dataset.final) el.textContent = el.dataset.final; });
			cur = n;
			tabs.forEach(function (t, i) { t.setAttribute("aria-selected", i === n ? "true" : "false"); t.tabIndex = i === n ? 0 : -1; panels[i].hidden = i !== n; });
			crumb.textContent = tabs[n].dataset.crumb;
			place();
			if (canAnimate && panels[n].animate) play(panels[n], first);
			restart();
		}
		/* Choosing a product shows it at once; the tour waits while the pointer is inside, then carries on from there */
		function choose(n) { select(n); }
		tabs.forEach(function (t, i) {
			t.addEventListener("click", function () { choose(i); });
			t.addEventListener("keydown", function (e) {
				var last = tabs.length - 1, n = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: last }[e.key];
				if (n === undefined) return;
				e.preventDefault(); n = n > last ? 0 : n < 0 ? last : n; choose(n); tabs[n].focus();
			});
		});
		ws.classList.add("is-ready");
		window.addEventListener("resize", place);
		if (doc.fonts && doc.fonts.ready) doc.fonts.ready.then(place);
		if (!canAnimate) { place(); return; }
		if (pauseBtn) pauseBtn.hidden = false;
		bar.addEventListener("animationend", function () { select((cur + 1) % tabs.length); });
		/* Hold while the pointer or keyboard is inside, or the workspace is off screen */
		var win = $(".abx-win--main", ws), over = false, focus = false, seen = true;
		function hold() { ws.classList.toggle("is-held", over || focus || !seen); }
		win.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") { over = true; hold(); } });
		win.addEventListener("pointerleave", function () { over = false; hold(); });
		win.addEventListener("focusin", function (e) { focus = e.target !== pauseBtn && e.target.matches(":focus-visible"); hold(); });
		win.addEventListener("focusout", function () { focus = false; hold(); });
		new IntersectionObserver(function (en) { seen = en[en.length - 1].isIntersecting; hold(); }, { threshold: 0.2 }).observe(win);
		select(0, true);
	})();

	/* Pause or play all looping motion (WCAG 2.2.2) */
	if (pauseBtn) {
		pauseBtn.addEventListener("click", function () {
			paused = !paused;
			root.classList.toggle("abx-paused", paused);
			pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
			$("span", pauseBtn).textContent = paused ? "Play animation" : "Pause animation";
			pauseBtn.querySelector("svg").innerHTML = paused
				? '<path d="M7 5v14l12-7z"/>'
				: '<rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/>';
			var svg = $(".abx-hero__path"); if (svg && svg.pauseAnimations) { paused ? svg.pauseAnimations() : svg.unpauseAnimations(); }
		});
	}

	/* Pointer spotlight on cards */
	if (window.matchMedia("(pointer: fine)").matches) {
		doc.addEventListener("pointermove", function (e) {
			var el = e.target.closest && e.target.closest("[data-spot]");
			if (!el) return;
			var r = el.getBoundingClientRect();
			el.style.setProperty("--mx", (e.clientX - r.left) + "px");
			el.style.setProperty("--my", (e.clientY - r.top) + "px");
		}, { passive: true });
	}

	/* Product demo screens. The HTML holds the final state; JS replays the story on top of it. */
	var demos = {};
	function typeInto(el, text, speed, timers) {
		el.textContent = ""; el.classList.add("abx-caret");
		var i = 0;
		(function tick() {
			el.textContent = text.slice(0, i);
			if (i++ < text.length) timers.push(setTimeout(tick, speed));
			else el.classList.remove("abx-caret");
		})();
	}
	function setStatus(em, cls, label) { em.className = "abx-st abx-st--" + cls; em.textContent = label; }
	function makeDemo(app) {
		var kind = app.dataset.demo, timers = [], btn = $("[data-demo-toggle]", app);
		var rows = $$("[data-row]", app), meter = $("[data-meter]", app), count = $("[data-count]", app);
		rows.forEach(function (r) { var em = $("[data-status]", r); em.dataset.cls = em.className.replace("abx-st abx-st--", ""); });
		var done = rows.filter(function (r) { return $("[data-status]", r).dataset.cls !== "rev"; }).length;
		var matching = !!$("[data-match]", app); /* rows matched one by one; the rest need a person */
		var typer = $("[data-type]", app), fullText = typer ? typer.textContent.trim() : "";
		var flowChoices = $$("[data-flow-choice]", app), flowScenes = $$("[data-flow-scene]", app);
		var flowKey = flowChoices.length ? flowChoices[0].dataset.flowChoice : "";
		function selectFlow(key, animate) {
			flowKey = key;
			flowChoices.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.flowChoice === key)); });
			var scene = null;
			flowScenes.forEach(function (el) {
				el.hidden = el.dataset.flowScene !== key;
				if (!el.hidden) scene = el;
			});
			if (!scene) return 0;
			var steps = $$("[data-flow-step]", scene);
			steps.forEach(function (el) { el.classList.toggle("abx-stage-wait", animate); });
			if (!animate) return 0;
			app.classList.add("abx-demo-playing");
			steps.forEach(function (el, i) { at(120 + i * 620, function () { el.classList.remove("abx-stage-wait"); }); });
			var duration = 120 + steps.length * 620 + 1500;
			at(duration - 800, function () { app.classList.remove("abx-demo-playing"); });
			return duration;
		}
		function playFlows(startKey, auto) {
			var index = flowChoices.findIndex(function (b) { return b.dataset.flowChoice === startKey; });
			if (index < 0) index = 0;
			function next(i) {
				var duration = selectFlow(flowChoices[i].dataset.flowChoice, canAnimate);
				if (auto && canAnimate && i + 1 < flowChoices.length) at(duration + 250, function () { next(i + 1); });
			}
			if (flowChoices.length) next(index);
		}
		flowChoices.forEach(function (b) {
			b.addEventListener("click", function () { finish(); playFlows(b.dataset.flowChoice, false); });
		});
		function stop() { timers.forEach(clearTimeout); timers = []; }
		function at(ms, fn) { timers.push(setTimeout(fn, ms)); }
		function finish() {
			stop();
			app.classList.remove("abx-demo-playing");
			if (kind === "portal") setStatus($("[data-portal-auth]", app), "ok", "Authorized");
			$$(".abx-stage-wait", app).forEach(function (el) { el.classList.remove("abx-stage-wait"); });
			rows.forEach(function (r) {
				var em = $("[data-status]", r); setStatus(em, em.dataset.cls, em.dataset.final);
				r.classList.remove("is-scan", "is-run"); var m = $("[data-match]", r); if (m) m.classList.remove("is-hidden");
				if (kind === "audit" && em.dataset.cls === "rev") r.classList.add("is-flag");
			});
			if (meter) meter.style.width = matching ? (done / rows.length * 100) + "%" : "100%";
			if (count) count.textContent = String(matching ? done : rows.length);
			$$(".is-hidden", app).forEach(function (h) { h.classList.remove("is-hidden"); });
			if (typer) { typer.textContent = fullText; typer.classList.remove("abx-caret"); }
			if (flowChoices.length) selectFlow(flowKey, false);
		}
		function play() {
			stop();
			if (!canAnimate) { finish(); return; }
			if (flowChoices.length && kind !== "portal") { playFlows(flowChoices[0].dataset.flowChoice, true); return; }
			var resolved = 0;
			if (matching) {
				rows.forEach(function (r) { r.classList.remove("is-scan"); $("[data-match]", r).classList.add("is-hidden"); setStatus($("[data-status]", r), "wait", "Waiting"); });
				meter.style.width = "0%"; count.textContent = "0";
				rows.forEach(function (r, i) {
					var t = 200 + i * 480;
					at(t, function () { rows.forEach(function (x) { x.classList.remove("is-scan"); }); r.classList.add("is-scan"); setStatus($("[data-status]", r), "wait", "Matching"); });
					at(t + 280, function () {
						$("[data-match]", r).classList.remove("is-hidden");
						var em = $("[data-status]", r); setStatus(em, em.dataset.cls, em.dataset.final);
						if (em.dataset.cls !== "rev") { resolved++; count.textContent = String(resolved); }
						meter.style.width = ((i + 1) / rows.length * 100) + "%";
					});
				});
				at(200 + rows.length * 480 + 150, function () { rows.forEach(function (x) { x.classList.remove("is-scan"); }); meter.style.width = (done / rows.length * 100) + "%"; });
			} else if (kind === "audit") {
				var ex = $("[data-explain]", app); ex.classList.add("is-hidden"); typer.textContent = "";
				rows.forEach(function (r) { r.classList.remove("is-flag"); r.classList.add("is-run"); setStatus($("[data-status]", r), "wait", "Checking"); });
				meter.style.width = "0%"; count.textContent = "0";
				rows.forEach(function (r, i) {
					at(400 + i * 320, function () {
						r.classList.remove("is-run"); var em = $("[data-status]", r); setStatus(em, em.dataset.cls, em.dataset.final);
						if (em.dataset.cls === "rev") r.classList.add("is-flag");
						count.textContent = String(i + 1); meter.style.width = ((i + 1) / rows.length * 100) + "%";
					});
				});
				at(400 + rows.length * 320 + 200, function () { ex.classList.remove("is-hidden"); typeInto(typer, fullText, 10, timers); });
			} else if (kind === "portal") {
				var portalRows = $$(".abx-portal-ai-row", app), output = $("[data-explain]", app), auth = $("[data-portal-auth]", app);
				output.classList.add("is-hidden"); typer.textContent = ""; typer.classList.remove("abx-caret");
				var preview = $("[data-portal-preview]", app); if (preview) preview.classList.add("abx-stage-wait");
				setStatus(auth, "wait", "Checking");
				portalRows.forEach(function (r) { r.classList.remove("is-run"); setStatus($("[data-status]", r), "wait", "Waiting"); });
				meter.style.width = "0%"; count.textContent = "0";
				portalRows.forEach(function (r, i) {
					var t = 250 + i * 700;
					at(t, function () { r.classList.add("is-run"); setStatus($("[data-status]", r), "wait", "Checking"); });
					at(t + 470, function () {
						r.classList.remove("is-run"); var em = $("[data-status]", r); setStatus(em, em.dataset.cls, em.dataset.final);
						if (i === 0) setStatus(auth, "ok", "Authorized");
						count.textContent = String(i + 1); meter.style.width = ((i + 1) / portalRows.length * 100) + "%";
					});
				});
				at(450 + portalRows.length * 700, function () { output.classList.remove("is-hidden"); typeInto(typer, fullText, 18, timers); if (preview) preview.classList.remove("abx-stage-wait"); if (flowChoices.length) playFlows(flowChoices[0].dataset.flowChoice, false); });
			} else if (app.classList.contains("abx-play")) {
				var steps = $$("[data-step]", app), last = 0;
				steps.forEach(function (el) { el.classList.add("abx-stage-wait"); last = Math.max(last, +el.dataset.step); });
				typer.textContent = ""; typer.classList.remove("abx-caret");
				app.classList.add("abx-demo-playing");
				steps.forEach(function (el) { at(150 + el.dataset.step * 420, function () { el.classList.remove("abx-stage-wait"); }); });
				at(150 + last * 420 + 250, function () { typeInto(typer, fullText, 14, timers); });
				at(150 + last * 420 + 400 + fullText.length * 14, function () { app.classList.remove("abx-demo-playing"); });
			} else if (kind === "collections") {
				var invs = $$("[data-inv]", app), mail = $("[data-mail]", app);
				invs.forEach(function (x) { x.classList.remove("is-sel"); }); mail.classList.add("is-hidden"); typer.textContent = "";
				invs.forEach(function (x, i) { at(300 + i * 350, function () { invs.forEach(function (y) { y.classList.remove("is-sel"); }); x.classList.add("is-sel"); }); });
				at(300 + invs.length * 350, function () { invs.forEach(function (y) { y.classList.remove("is-sel"); }); invs[1].classList.add("is-sel"); });
				at(300 + invs.length * 350 + 400, function () { mail.classList.remove("is-hidden"); });
				at(300 + invs.length * 350 + 800, function () { typeInto(typer, fullText, 10, timers); });
			}
		}
		if (btn && canAnimate) { btn.hidden = false; btn.addEventListener("click", play); }
		return { play: play, finish: finish, stop: stop };
	}
	$$("[data-demo]").forEach(function (app) { demos[app.dataset.demo] = makeDemo(app); });
	if (canAnimate) {
		/* Products tour: play the open module's demo, then move to the next one. The bar on the open module keeps the time. */
		var tour = $("[data-tour]"), aiSec = tour && tour.closest("section"), tourBtn = $("[data-tour-toggle]");
		function playOpen() {
			var open = $("[role=tabpanel]:not([hidden]) [data-demo]", aiSec);
			$$("[data-demo]", aiSec).forEach(function (app) { demos[app.dataset.demo].finish(); });
			if (open) demos[open.dataset.demo].play();
		}
		if (aiSec && tour) {
			var mods = $$("[role=tab]", tour), list = $("[role=tablist]", tour), auto = false, wide = window.matchMedia("(min-width: 961px)");
			var ICONS = ['<rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/>', '<path d="M7 5v14l12-7z"/>'];
			function setTour(on) {
				tour.classList.toggle("is-off", !on);
				tourBtn.setAttribute("aria-pressed", on ? "false" : "true");
				$("svg", tourBtn).innerHTML = ICONS[on ? 0 : 1]; $("span", tourBtn).textContent = on ? "Pause" : "Play";
			}
			mods.forEach(function (t) {
				t.addEventListener("click", function () {
					/* A module someone chose stays twice as long */
					tour.classList.toggle("is-picked", !auto);
					/* Bring the module into view inside the list only; the page itself never moves */
					var tr = t.getBoundingClientRect(), lr = list.getBoundingClientRect();
					list.scrollTo({ left: list.scrollLeft + tr.left - lr.left - 16, top: list.scrollTop + tr.top - lr.top - (lr.height - tr.height) / 2, behavior: "smooth" });
					playOpen();
				});
				t.addEventListener("keyup", function (e) { if (/Arrow|Home|End/.test(e.key)) { tour.classList.add("is-picked"); playOpen(); } });
			});
			list.addEventListener("animationend", function (e) {
				if (e.animationName !== "abx-fill") return;
				var i = mods.findIndex(function (t) { return t.getAttribute("aria-selected") === "true"; });
				auto = true; mods[(i + 1) % mods.length].click(); auto = false;
			});
			window.addEventListener("hashchange", function () { if (/^#mod-[a-z-]+$/.test(window.location.hash)) playOpen(); });
			tourBtn.addEventListener("click", function () { setTour(tour.classList.contains("is-off")); });
			setTour(true); tourBtn.hidden = !wide.matches;
			wide.addEventListener("change", function () { tourBtn.hidden = !wide.matches; });
			/* Runs only while the section is on screen, and waits for keyboard users */
			tour.addEventListener("focusin", function (e) { tour.classList.toggle("is-held", e.target !== tourBtn && e.target.matches(":focus-visible")); });
			tour.addEventListener("focusout", function () { tour.classList.remove("is-held"); });
			var started = false;
			new IntersectionObserver(function (en) {
				var on = en[en.length - 1].isIntersecting;
				tour.classList.toggle("is-running", on);
				if (on && !started) { started = true; playOpen(); }
			}, { threshold: 0.25 }).observe(tour);
		}
	}

	/* Projects: run the first flow animation when the section comes into view */
	var projSec = $("#projects");
	if (projSec && canAnimate) {
		var po = new IntersectionObserver(function (en) {
			if (!en[0].isIntersecting) return; po.disconnect();
			var f = $("[role=tabpanel]:not([hidden]) .abx-wf-wrap", projSec); if (f) { f.classList.add("is-run"); f.closest("[role=tabpanel]").classList.add("is-in"); }
		}, { threshold: 0.2 });
		po.observe(projSec);
	}

	/* Screenshot lightbox (falls back to opening the image if <dialog> is unsupported) */
	var lb = $("#abx-lightbox");
	if (lb && typeof lb.showModal === "function") {
		var lbImg = $("img", lb), lastShot = null;
		doc.addEventListener("click", function (e) {
			var a = e.target.closest && e.target.closest("[data-lightbox]");
			if (!a) return;
			e.preventDefault(); lastShot = a;
			lbImg.src = a.getAttribute("href"); lbImg.alt = $("img", a).alt;
			lb.showModal();
		});
		$(".abx-lightbox__close", lb).addEventListener("click", function () { lb.close(); });
		lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });
		lb.addEventListener("close", function () { if (lastShot) lastShot.focus(); });
	}

	/* Workflows light up in step with scrolling. Everything stays visible; only emphasis changes. */
	(function () {
		var wraps = $$("[data-wf]");
		if (!wraps.length || !canAnimate) return;
		wraps.forEach(function (w) { w.classList.add("is-sync"); });
		var queued = false;
		function sync() {
			queued = false;
			var line = window.innerHeight * 0.72;
			wraps.forEach(function (w) {
				if (!w.offsetParent) return; /* hidden tab */
				var r = w.getBoundingClientRect();
				var p = Math.max(0, Math.min(1, (line - r.top) / Math.max(1, r.height - 40)));
				w.style.setProperty("--wf", p.toFixed(3));
				var done = p >= 0.98;
				w.style.setProperty("--wf-end", done ? "1" : ".6"); w.style.setProperty("--wf-end-o", done ? "1" : ".35");
				$$(".abx-wstep", w).forEach(function (st) {
					var sr = st.getBoundingClientRect();
					st.classList.toggle("is-lit", sr.top + 30 < line);
				});
			});
		}
		window.abxSyncFlows = function () { requestAnimationFrame(sync); setTimeout(sync, 420); };
		window.addEventListener("scroll", function () { if (!queued) { queued = true; requestAnimationFrame(sync); } }, { passive: true });
		window.addEventListener("resize", sync);
		sync();
	})();

	/* Hero: layered depth as the page scrolls (no scroll hijacking) */
	(function () {
		var st = $(".abx-stage"); if (!st || !canAnimate) return;
		var layers = [[$(".abx-win--main", st), 0.06], [$(".abx-win--ai", st), 0.12], [$(".abx-win--chip", st), 0.18]];
		var q = false;
		function upd() {
			q = false;
			var y = window.scrollY; if (y > window.innerHeight * 1.2) return;
			layers.forEach(function (l) { if (l[0]) l[0].style.translate = "0 " + (-y * l[1]).toFixed(1) + "px"; });
		}
		window.addEventListener("scroll", function () { if (!q) { q = true; requestAnimationFrame(upd); } }, { passive: true });
	})();
	/* Help Center: suggestions while typing (the form still submits to /help?q= without JS) */
	$$("[data-help-search]").forEach(function (form) {
		var input = $("input[type=search]", form), list = $(".abx-hsearch__suggest", form);
		if (!input || !list || !window.fetch) return;
		var timer, last = "", active = -1;
		function close() { list.hidden = true; list.innerHTML = ""; active = -1; input.setAttribute("aria-expanded", "false"); }
		function esc(t) { var d = doc.createElement("div"); d.textContent = t || ""; return d.innerHTML; }
		function render(rows, q) {
			if (!rows.length) { close(); return; }
			list.innerHTML = rows.map(function (r, i) {
				return '<li role="option" id="hs-' + i + '"><a href="' + esc(r.url) + '"><small>' + esc(r.category) + (r.section ? " · " + esc(r.section) : "") + "</small><b>" + esc(r.title) + "</b></a></li>";
			}).join("") + '<li class="abx-hsearch__all"><a href="/help?q=' + encodeURIComponent(q) + '">See all results</a></li>';
			list.hidden = false; input.setAttribute("aria-expanded", "true");
		}
		input.addEventListener("input", function () {
			var q = input.value.trim(); clearTimeout(timer);
			if (q.length < 2) { close(); return; }
			timer = setTimeout(function () {
				if (q === last) return; last = q;
				fetch("/api/method/abenext_website.help.search_api?q=" + encodeURIComponent(q), { headers: { "Accept": "application/json" } })
					.then(function (r) { return r.ok ? r.json() : { message: [] }; })
					.then(function (d) { if (input.value.trim() === q) render(d.message || [], q); })
					.catch(close);
			}, 220);
		});
		input.addEventListener("keydown", function (e) {
			var items = $$("li a", list); if (list.hidden || !items.length) return;
			if (e.key === "ArrowDown" || e.key === "ArrowUp") {
				e.preventDefault();
				active = (active + (e.key === "ArrowDown" ? 1 : -1) + items.length) % items.length;
				items.forEach(function (a, i) { a.parentNode.classList.toggle("is-active", i === active); });
				input.setAttribute("aria-activedescendant", items[active].parentNode.id || "");
			} else if (e.key === "Enter" && active >= 0) { e.preventDefault(); window.location = items[active].href; }
			else if (e.key === "Escape") { close(); }
		});
		doc.addEventListener("click", function (e) { if (!form.contains(e.target)) close(); });
	});

	/* Help article: was this helpful? */
	(function () {
		var box = $("[data-help-feedback]"); if (!box || !window.fetch) return;
		$$("[data-vote]", box).forEach(function (b) {
			b.addEventListener("click", function () {
				var body = new URLSearchParams({ article: box.getAttribute("data-help-feedback"), helpful: b.getAttribute("data-vote") });
				$$("[data-vote]", box).forEach(function (x) { x.disabled = true; });
				fetch("/api/method/abenext_website.help.feedback", { method: "POST", credentials: "same-origin", headers: { "Accept": "application/json", "X-Frappe-CSRF-Token": box.dataset.csrf || "" }, body: body })
					.catch(function () {}).then(function () { $(".abx-hfeedback__done", box).hidden = false; });
			});
		});
	})();

	/* Help article: enlarge screenshots */
	(function () {
		var dlg = $("[data-lightbox]"), art = $("[data-help-article]");
		if (!dlg || !art || typeof dlg.showModal !== "function") return;
		var img = $("img", dlg), cap = $("p", dlg), opener = null;
		$$("figure img, img.abx-hshot", art).forEach(function (im) {
			var btn = doc.createElement("button");
			btn.type = "button"; btn.className = "abx-zoom";
			btn.setAttribute("aria-label", "Enlarge screenshot: " + (im.alt || ""));
			im.parentNode.insertBefore(btn, im); btn.appendChild(im);
			btn.addEventListener("click", function () {
				opener = btn; img.src = im.currentSrc || im.src; img.alt = im.alt;
				var fc = im.closest("figure") && $("figcaption", im.closest("figure"));
				cap.textContent = fc ? fc.textContent : (im.alt || ""); dlg.showModal();
			});
		});
		function shut() { dlg.close(); }
		$("[data-lightbox-close]", dlg).addEventListener("click", shut);
		dlg.addEventListener("click", function (e) { if (e.target === dlg) shut(); });
		dlg.addEventListener("close", function () { img.removeAttribute("src"); if (opener) opener.focus(); });
	})();

	/* Solutions: choosing one shows all of it on the same page. The address, title and breadcrumb follow, and Back works. */
	(function () {
		var box = $("[data-solutions]"); if (!box) return;
		var links = $$("[data-solution]", box), panels = $$(".abx-solp__panel", box);
		var h1 = $(".abx-phead h1"), lead = $(".abx-phead .abx-phead__lead"), crumbs = $(".abx-crumbs");
		var first = { title: doc.title, h1: h1.textContent, lead: lead.textContent, crumbs: crumbs.innerHTML, slug: ($("[aria-current]", box).dataset.solution) };
		var start = location.pathname;
		function show(slug, head) {
			var panel = doc.getElementById("solution-" + slug); if (!panel) return null;
			links.forEach(function (a) { if (a.dataset.solution === slug) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
			panels.forEach(function (p) { p.hidden = p !== panel; });
			if (!head) { doc.title = first.title; h1.textContent = first.h1; lead.textContent = first.lead; crumbs.innerHTML = first.crumbs; return panel; }
			doc.title = panel.dataset.title; h1.textContent = panel.dataset.name; lead.textContent = panel.dataset.tagline;
			crumbs.innerHTML = '<a href="/">Home</a><span aria-hidden="true">/</span><a href="/solutions">Solutions</a><span aria-hidden="true">/</span><span aria-current="page"></span>';
			crumbs.lastChild.textContent = panel.dataset.name;
			return panel;
		}
		box.addEventListener("click", function (e) {
			var a = e.target.closest("[data-solution]");
			if (!a || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
			e.preventDefault();
			var panel = show(a.dataset.solution, true);
			if (location.pathname !== a.pathname) history.pushState({ solution: a.dataset.solution }, "", a.href);
			if (e.detail === 0) panel.focus({ preventScroll: true }); /* opened from the keyboard */
			var top = panel.getBoundingClientRect().top, hh = header ? header.offsetHeight : 80;
			if (top < hh || top > window.innerHeight * .6) window.scrollTo({ top: window.scrollY + top - hh - 16, behavior: reduce.matches ? "auto" : "smooth" });
			if (!reduce.matches && panel.animate) panel.animate([{ opacity: 0, transform: "translateY(10px)" }, { opacity: 1, transform: "none" }], { duration: 280, easing: "cubic-bezier(0.16,1,0.3,1)" });
		});
		window.addEventListener("popstate", function () {
			var slug = location.pathname.split("/solutions/")[1];
			if (location.pathname === start) show(first.slug, false); else if (slug) show(slug, true);
		});
	})();

	/* Service pages: the first case study shows straight away; choosing another project swaps it in place.
	   Without JavaScript the choices link to each project's own page. */
	$$("[data-cases]").forEach(function (box) {
		var links = $$("[data-case]", box), panels = $$(".abx-case", box);
		box.addEventListener("click", function (e) {
			var a = e.target.closest("[data-case]");
			if (!a || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
			e.preventDefault();
			var p = doc.getElementById("case-" + a.dataset.case);
			links.forEach(function (l) { if (l === a) l.setAttribute("aria-current", "true"); else l.removeAttribute("aria-current"); });
			panels.forEach(function (x) { x.hidden = x !== p; });
			if (e.detail === 0) p.focus({ preventScroll: true }); /* chosen from the keyboard */
			var top = p.getBoundingClientRect().top, hh = header ? header.offsetHeight : 80;
			if (top < hh || top > window.innerHeight * .6) window.scrollTo({ top: window.scrollY + top - hh - 16, behavior: reduce.matches ? "auto" : "smooth" });
			if (!reduce.matches && p.animate) p.animate([{ opacity: 0, transform: "translateY(10px)" }, { opacity: 1, transform: "none" }], { duration: 280, easing: "cubic-bezier(0.16,1,0.3,1)" });
		});
	});

	/* Service demos and steps: play once when they come into view; demos can be replayed. */
	(function () {
		var els = $$("[data-run]"); if (!els.length || reduce.matches || !("IntersectionObserver" in window)) return;
		var io = new IntersectionObserver(function (es) {
			es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.remove("is-wait"); e.target.classList.add("is-run"); io.unobserve(e.target); } });
		}, { threshold: .35 });
		els.forEach(function (el) {
			el.classList.add("is-wait"); io.observe(el);
			var again = $("[data-run-again]", el); if (!again) return;
			again.hidden = false;
			again.addEventListener("click", function () { el.classList.remove("is-run"); void el.offsetWidth; el.classList.add("is-run"); });
		});
	})();

	/* Solutions: a module demo plays once when its panel comes into view. Its own Replay button starts it again. */
	if (canAnimate && "IntersectionObserver" in window) {
		var once = new IntersectionObserver(function (es) {
			es.forEach(function (e) { var app = $("[data-demo]", e.target); if (e.isIntersecting && app && demos[app.dataset.demo]) { demos[app.dataset.demo].play(); once.unobserve(e.target); } });
		}, { threshold: .35 });
		$$("[data-demo-once]").forEach(function (el) { once.observe(el); });
	}

	/* Signed in? Pages are cached for everyone, so the header learns it from Frappe's user_id cookie. */
	(function () {
		var m = doc.cookie.match(/(?:^|;\s*)user_id=([^;]*)/);
		var user = m ? decodeURIComponent(m[1]) : "";
		if (!user || user === "Guest") return;
		$$("[data-account-link]").forEach(function (a) { a.textContent = "Your account"; a.setAttribute("href", "/portal"); });
	})();

})();
