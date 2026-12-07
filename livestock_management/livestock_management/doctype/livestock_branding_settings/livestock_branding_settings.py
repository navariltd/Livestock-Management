from __future__ import annotations

from frappe.model.document import Document

from livestock_management.branding import invalidate_branding_cache, validate_branding


class LivestockBrandingSettings(Document):
	def validate(self):
		validate_branding(self)

	def on_update(self):
		invalidate_branding_cache(self)
