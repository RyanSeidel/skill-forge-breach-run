import 'package:forge_ui/forge_ui.dart';
import 'package:material_ui/material_ui.dart';

import 'app_info.dart';
import 'breach/breach_store.dart';
import 'breach/room_bank.dart';
import 'dev/shots.dart';
import 'screens/breach/breach_home_screen.dart';
import 'widgets/code_block.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  ForgeBrand.title = AppInfo.title;
  ForgeBrand.subtitle = AppInfo.subtitle;
  ForgeBrand.version = AppInfo.version;
  await ThemeController.load(); // restore the player's saved theme
  runApp(ForgeApp(
    title: 'Skill Forge: Breach Run',
    home: shotsEnabled
        ? await buildShot()
        : LoadingScreen(
            loadContent: RoomBank.instance.load,
            loadSaves: BreachStore.instance.load,
            next: () => const BreachHomeScreen(),
            extraFonts: [CodeBlock.style(14, Colors.white)],
            // The themes' own line 4 talks about exam objectives.
            contentLines: const {
              'neon': 'INDEXING BREACH ROOMS',
              'terminal': 'SCANNING TARGET ROOMS',
              'forest': 'Mapping the dungeon',
            },
          ),
  ));
}
