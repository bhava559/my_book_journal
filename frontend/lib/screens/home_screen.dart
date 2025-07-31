import 'package:flutter/material.dart';
import '../services/firebase_service.dart';
import 'login_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({
    super.key,
    required this.userName,
    required this.userEmail,
    required this.userRole,
    required this.userId,
  });

  final String userName;
  final String userEmail;
  final String userRole;
  final String userId;

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  void handleLogout() async {
    await FirebaseService.signOut();
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(
        builder: (context) => const LoginScreen(),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: getAppBar(),
      drawer: getDrawer(),
      body: getBody(),
    );
  }

  PreferredSizeWidget getAppBar() {
    return AppBar(
      title: Text('Welcome ${widget.userName}'),
    );
  }

  Widget getDrawer() {
    return Drawer(
      child: ListView(
        padding: EdgeInsets.zero,
        children: [
          getDrawerHeader(),
          ListTile(
            title: Text('Logout'),
            onTap: handleLogout,
          ),
        ],
      ),
    );
  }

  Widget getDrawerHeader() {
    return UserAccountsDrawerHeader(
      accountName: Text(widget.userName),
      accountEmail: Text(widget.userEmail),
    );
  }

  Widget getBody() {
    return Center(
      child: Text('Logged in as ${widget.userRole}'),
    );
  }
}
