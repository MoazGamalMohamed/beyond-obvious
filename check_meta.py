"""Safe check: confirms the token resolves the Page + Instagram. Posts nothing."""
import os, re
import meta_common as M

# Shape of the stored secret, WITHOUT revealing it (length + yes/no facts only).
_raw = os.environ.get("META_TOKEN", "") or ""
_cln = M.clean_token(_raw)
print("TOKEN SHAPE: len=%d starts_EAA=%s whitespace=%s newline=%s quotes=%s "
      "prefix_eq_or_colon=%s pipe=%s | cleaned: len=%d starts_EAA=%s changed_by_cleaning=%s "
      "looks_like_app_secret(hex32)=%s digits_only(app/page id?)=%s"
      % (len(_raw), _raw.startswith("EAA"), bool(re.search(r"\s", _raw)), "\n" in _raw,
         bool(re.search("[\"']", _raw)), bool(re.search(r"^[A-Za-z_]+[=:]", _raw.strip())),
         "|" in _raw, len(_cln), _cln.startswith("EAA"), _cln != _raw,
         bool(re.fullmatch(r"[0-9a-f]{32}", _cln)), _cln.isdigit()))
try:
    pid, name, ptok, ig = M.resolve()
    print("PAGE:", name, "(", pid, ")")
    print("INSTAGRAM:", ig if ig else "NOT LINKED")
    if ig:
        lim = M.get("%s/content_publishing_limit" % ig, tok=ptok, fields="quota_usage,config")
        print("IG publishing quota:", lim.get("data"))
    # report the stored token's type + expiry (for longevity)
    import datetime
    dbg = M.get("debug_token", input_token=M.token()).get("data", {})
    ea = dbg.get("expires_at")
    when = "never" if not ea else datetime.datetime.utcfromtimestamp(ea).strftime("%Y-%m-%d")
    print("STORED TOKEN type:", dbg.get("type"), "| expires:", when)
    print("RESULT:", "OK" if ig else "IG_NOT_LINKED")
except Exception as e:
    print("RESULT: ERROR", e)
    raise
