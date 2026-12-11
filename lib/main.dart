import 'package:material_ui/material_ui.dart';

import 'screens/loading_screen.dart';
import 'theme.dart';
import 'widgets/cyber_background.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const SecPlusApp());
}

class SecPlusApp extends StatelessWidget {
  const SecPlusApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Security+ Quest',
      debugShowCheckedModeBanner: false,
      theme: buildTheme(),
      builder: (context, child) => PointerTracker(child: child!),
      home: const LoadingScreen(),
    );
  }
}
