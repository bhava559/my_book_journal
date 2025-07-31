import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:firebase_auth/firebase_auth.dart';
import '../models/response_model.dart';
import '../my_const.dart';

class ApiService {
  static Future<ResponseModel> sendUserData(String email, String name, String imageUrl) async {
    String? token = await FirebaseAuth.instance.currentUser?.getIdToken();

    http.Response res = await http.post(
      Uri.parse('$baseUrl/user/create'),
      headers: {
        'Authorization': 'Bearer $token',
        'Content-Type': 'application/json',
      },
      body: jsonEncode({
        'email': email,
        'name': name,
        'image': imageUrl,
        'token': token,
      }),
    );

    Map<String, dynamic> json = jsonDecode(res.body);
    return ResponseModel.fromJson(json);
  }
}
