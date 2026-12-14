import 'package:material_ui/material_ui.dart';

import 'dev/shots.dart';
import 'screens/loading_screen.dart';
import 'themes/game_theme.dart';
import 'themes/themes.dart';
import 'widgets/parallax.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await ThemeController.load(); // restore the player's saved theme
  if (shotsEnabled) {
    runApp(SkillForgeApp(home: await buildShot()));
    return;
  }
  runApp(const SkillForgeApp());
}

class SkillForgeApp extends StatelessWidget {
  const SkillForgeApp({super.key, this.home = const LoadingScreen()});

  final Widget home;

  @override
  Widget build(BuildContext context) {
    return ValueListenableBuilder<GameTheme>(
      valueListenable: ThemeController.current,
      builder: (context, theme, _) => MaterialApp(
        title: 'Skill Forge',
        debugShowCheckedModeBanner: false,
        theme: theme.materialTheme(),
        builder: (context, child) => GameThemeScope(
          notifier: ThemeController.current,
          child: PointerTracker(child: child!),
        ),
        home: home,
      ),
    );
  }
}
