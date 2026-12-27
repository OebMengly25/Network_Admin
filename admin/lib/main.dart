import 'package:dio/dio.dart';
import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Sign In Demo',
      theme: ThemeData(colorScheme: ColorScheme.fromSeed(seedColor: Color.fromARGB(255, 121, 7, 7))),
      home: const MyHomePage(title: 'Sign In Page'),
      debugShowCheckedModeBanner: false,
    );
  }
}

class MyHomePage extends StatefulWidget {
  const MyHomePage({super.key, required this.title});

  final String title;

  @override
  State<MyHomePage> createState() => _MyHomePageState();
}

class _MyHomePageState extends State<MyHomePage> {
  String status = 'status';

  TextEditingController? controller_username = TextEditingController();
  TextEditingController? controller_password = TextEditingController();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Theme.of(context).colorScheme.primary,
      ),
      body: Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16.0),
          child: ConstrainedBox(
            constraints: BoxConstraints(maxWidth: 400),
            child: Column(
              children: [
                // username
                SizedBox(
                  height: 50,
                  width: 200,
                  child: TextField(
                    controller: controller_username,
                    decoration: const InputDecoration(
                      labelText: 'Username',
                      border: OutlineInputBorder(),
                    ),
                  ),
                ),
                SizedBox(height: 20),
                // password
                SizedBox(
                  height: 50,
                  width: 200,
                  child: TextField(
                    controller: controller_password,
                    decoration: const InputDecoration(
                      labelText: 'Password',
                      border: OutlineInputBorder(),
                    ),
                  ),
                ),
                SizedBox(height: 20),
                OutlinedButton(
                  onPressed: () {
                    on_sign_in();
                  },
                  child: const Text('Sign In'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  void on_sign_in() async {
    final username = controller_username!.text;
    final password = controller_password!.text;

    final dio = Dio();
    try {
      final r = await dio.post(
        'http://localhost:8000/sign_in',
        queryParameters: {
          'username': username,
          'password': password,
        },
        // Options: Options(validateStatus: (status) => true),
      );

      // fastapi: 202 Accepted / 401 Unauthorized
      if (r.statusCode == 202) {
        setState(() {
          status = 'Login Success';
        });
      } else if (r.statusCode == 401) {
        setState(() {
          status = 'Login Failed';
        });
      } else {
        setState(() {
          status = 'Unknown Error';
        });
      }
    } on DioError catch (e) {
      setState(() {
        status = 'Network Error: ${e.message}';
      });
    }
    setState(() {});
  }
}
