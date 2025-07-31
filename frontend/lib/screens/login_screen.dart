import 'package:flutter/material.dart';
import '../models/response_model.dart';
import '../services/firebase_service.dart';
import '../services/api_service.dart';
import '../my_const.dart';
import 'home_screen.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  String userName = '';
  String userEmail = '';
  String userRole = '';
  String userId = '';
  String imageUrl = '';

  void handleLogin() async {
    Map<String, String>? user = await FirebaseService.signInWithGoogle();

    if (user != null) {
      userName = user['name'] ?? '';
      userEmail = user['email'] ?? '';
      imageUrl = user['image'] ?? '';

      ResponseModel response = await ApiService.sendUserData(userEmail, userName, imageUrl);

      if (response.success) {
        Map data = response.data;
        userId = data['userId'] ?? '';
        List roleList = data['roleArray'] ?? [];

        if (roleList.contains('admin')) {
          userRole = 'admin';
        }
        if (!roleList.contains('admin')) {
          userRole = 'user';
        }

        Navigator.pushReplacement(
          context,
          MaterialPageRoute(
            builder: (context) => HomeScreen(
              userName: userName,
              userEmail: userEmail,
              userRole: userRole,
              userId: userId,
            ),
          ),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: getBody(),
    );
  }

  Widget getBody() {
    return Center(
      child: ElevatedButton(
        onPressed: handleLogin,
        child: Text('Sign in with Google'),
      ),
    );
  }
}
