# Load a .bsk file first, then run this script from a ScriptModule.
# The layout contains Bespoke's saved/module-specific layout data; modules
# contains values read directly from the currently loaded runtime objects.

import json

import bespoke
import module


def export_structured_data():
   layout = json.loads(bespoke.get_layout_json())
   modules = []

   for path in bespoke.get_modules():
      current = module.get(path)
      if current is None:
         continue

      modules.append({
         "path": current.get_path(),
         "name": current.get_name(),
         "type": current.get_type(),
         "position": [current.get_position_x(), current.get_position_y()],
         "size": [current.get_width(), current.get_height()],
         "controls": [
            {"name": name, "value": value}
            for name, value in current.get_ui_control_values()
         ],
         "targets": current.get_targets(),
      })

   return {
      "layout": layout,
      "modules": modules,
   }


me.output(json.dumps(export_structured_data(), indent=2, ensure_ascii=False))
