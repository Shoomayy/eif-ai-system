class SafetyGuard:

    # 🧠 SAFE EXECUTION WRAPPER
    def safe_execute(self, func, fallback=None):

        try:
            return func()

        except Exception as e:

            return {
                "error": "system_handled_error",
                "message": str(e),
                "fallback_used": fallback
            }

    # 🚨 VALIDATION CHECK (INPUT SAFETY)
    def validate_input(self, data):

        if not data:
            return False

        if isinstance(data, str) and len(data.strip()) == 0:
            return False

        return True

    # 🧠 SAFE DICT ACCESS
    def safe_get(self, obj, key, default=None):

        if not isinstance(obj, dict):
            return default

        return obj.get(key, default)