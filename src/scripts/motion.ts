const key = 'sladefolio:motion';
const system = matchMedia('(prefers-reduced-motion: reduce)');
const root = document.documentElement;

function restoreChoice() {
	try {
		const value = localStorage.getItem(key);
		if (value === 'on' || value === 'off') root.dataset.motion = value;
		else delete root.dataset.motion;
	} catch {
		// Private browsing can still keep the choice for this visit.
	}
}

function notify() {
	window.dispatchEvent(new Event('slade:motionchange'));
}

/** Use the visitor's choice when set, otherwise follow their device. */
export function prefersReducedMotion(): boolean {
	const choice = root.dataset.motion;
	return choice ? choice === 'off' : system.matches;
}

export function setMotionEnabled(enabled: boolean) {
	const value = enabled ? 'on' : 'off';
	root.dataset.motion = value;
	try { localStorage.setItem(key, value); } catch { /* The page still remembers. */ }
	notify();
}

if (document.getElementById('world')) {
	restoreChoice();
	const systemChanged = () => { if (!root.dataset.motion) notify(); };
	if (system.addEventListener) system.addEventListener('change', systemChanged);
	else system.addListener(systemChanged);
	window.addEventListener('storage', (event) => {
		if (event.key === key || event.key === null) {
			restoreChoice();
			notify();
		}
	});
}
