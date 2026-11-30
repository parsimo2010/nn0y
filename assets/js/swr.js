function mismatchLoss(reflectedFraction, acceptedFraction) {
  if (reflectedFraction === 0) return 0;
  // Keep precision near both a perfect match and total reflection.
  return reflectedFraction < 0.5
    ? -10 * Math.log1p(-reflectedFraction) / Math.LN10
    : -10 * Math.log10(acceptedFraction);
}

export function fromSwr(swr) {
  if (!Number.isFinite(swr) || swr < 1) {
    throw new RangeError("Enter an SWR of 1 or greater.");
  }
  const reflectedFraction = ((swr - 1) / (swr + 1)) ** 2;
  // Algebraically 1 − |Γ|², without subtracting two nearly equal numbers.
  const acceptedFraction = (4 / (swr + 1)) / (1 + 1 / swr);
  return { swr, reflectedFraction, mismatchDb: mismatchLoss(reflectedFraction, acceptedFraction) };
}

export function fromPower(forward, reflected) {
  if (!Number.isFinite(forward) || forward <= 0) {
    throw new RangeError("Forward power must be greater than 0 W.");
  }
  if (!Number.isFinite(reflected) || reflected < 0 || reflected > forward) {
    throw new RangeError("Reflected power must be between 0 W and forward power.");
  }
  const reflectedFraction = reflected / forward;
  const acceptedFraction = (forward - reflected) / forward;
  // (1 + |Γ|) / (1 − |Γ|), rationalized to avoid cancellation near |Γ| = 1.
  const swr = (1 + Math.sqrt(reflectedFraction)) ** 2 / acceptedFraction;
  return { swr, reflectedFraction, mismatchDb: mismatchLoss(reflectedFraction, acceptedFraction) };
}

function initCalculator(form) {
  const find = (id) => form.querySelector(id);
  const mode = find("#swr-mode");
  const ratioFields = find("#swr-ratio-fields");
  const powerFields = find("#swr-power-fields");
  const ratio = find("#swr-ratio");
  const forward = find("#swr-forward");
  const reflected = find("#swr-reflected");
  const result = find("#swr-result");
  const format = (value) => Number.isFinite(value) ? value.toFixed(2) : "∞";

  function clearResult() {
    result.value = "";
    forward.setCustomValidity("");
    reflected.setCustomValidity("");
  }

  function setMode() {
    const usePower = mode.value === "power";
    ratioFields.hidden = ratio.disabled = usePower;
    powerFields.hidden = powerFields.disabled = !usePower;
    clearResult();
  }

  form.addEventListener("input", clearResult);
  mode.addEventListener("change", setMode);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    clearResult();
    const usePower = mode.value === "power";
    const forwardW = forward.valueAsNumber;
    if (usePower && forwardW <= 0) {
      forward.setCustomValidity("Forward power must be greater than 0 W.");
      forward.reportValidity();
      return;
    }
    if (usePower && reflected.valueAsNumber > forwardW) {
      reflected.setCustomValidity("Reflected power cannot exceed forward power.");
      reflected.reportValidity();
      return;
    }

    const reading = usePower ? fromPower(forwardW, reflected.valueAsNumber) : fromSwr(ratio.valueAsNumber);
    const ratioText = Number.isFinite(reading.swr) ? `${format(reading.swr)}:1` : "∞";
    result.value = `${ratioText} SWR · ${format(100 * reading.reflectedFraction)}% reflected · ${format(reading.mismatchDb)} dB mismatch loss`;
  });
  setMode();
  form.hidden = false;
}

if (typeof document !== "undefined") {
  const form = document.querySelector("#swr-form");
  if (form) initCalculator(form);
}
